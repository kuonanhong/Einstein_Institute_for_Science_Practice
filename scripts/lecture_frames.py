#!/usr/bin/env python3
"""Render a JSON array of lecture scenes to numbered 1280×720 PNG files.

Usage on macOS: python3 scripts/lecture_frames.py scenes.json outputdir
Requires only Python 3 and system frameworks. CoreText handles Traditional
Chinese punctuation, shaping, and per-glyph fallback in Unicode equations.
"""
import argparse
import ctypes as c
import json
import math
import os
import sys
import unicodedata
from dataclasses import dataclass
from pathlib import Path


def framework(name):
    return c.CDLL(f"/System/Library/Frameworks/{name}.framework/{name}")


if sys.platform != "darwin":
    raise SystemExit("This renderer requires macOS CoreText and CoreGraphics.")

cf, ct, cg, io = map(framework, ("CoreFoundation", "CoreText", "CoreGraphics", "ImageIO"))
P, D, L, U = c.c_void_p, c.c_double, c.c_long, c.c_uint32


class Range(c.Structure):
    _fields_ = [("start", L), ("length", L)]


class Rect(c.Structure):
    _fields_ = [(key, D) for key in ("x", "y", "w", "h")]


def bind(lib, name, result, *args):
    fn = getattr(lib, name)
    fn.argtypes, fn.restype = args, result
    return fn


release = bind(cf, "CFRelease", None, P)
cfstr = bind(cf, "CFStringCreateWithCString", P, P, c.c_char_p, U)
length = bind(cf, "CFStringGetLength", L, P)
dict_new = bind(cf, "CFDictionaryCreate", P, P, P, P, L, P, P)
attributed = bind(cf, "CFAttributedStringCreate", P, P, P, P)
file_url = bind(cf, "CFURLCreateFromFileSystemRepresentation", P, P, c.c_char_p, L, c.c_bool)
font_new = bind(ct, "CTFontCreateWithName", P, P, D, P)
typesetter = bind(ct, "CTTypesetterCreateWithAttributedString", P, P)
suggest = bind(ct, "CTTypesetterSuggestLineBreak", L, P, L, D)
cluster = bind(ct, "CTTypesetterSuggestClusterBreak", L, P, L, D)
make_line = bind(ct, "CTTypesetterCreateLine", P, P, Range)
measure = bind(ct, "CTLineGetTypographicBounds", D, P, P, P, P)
ink = bind(ct, "CTLineGetBoundsWithOptions", Rect, P, L)
draw_line = bind(ct, "CTLineDraw", None, P, P)
glyph_runs = bind(ct, "CTLineGetGlyphRuns", P, P)
run_attributes = bind(ct, "CTRunGetAttributes", P, P)
font_name = bind(ct, "CTFontCopyPostScriptName", P, P)
array_count = bind(cf, "CFArrayGetCount", L, P)
array_item = bind(cf, "CFArrayGetValueAtIndex", P, P, L)
lookup = bind(cf, "CFDictionaryGetValue", P, P, P)
to_utf8 = bind(cf, "CFStringGetCString", c.c_bool, P, P, L, U)
space_new = bind(cg, "CGColorSpaceCreateDeviceRGB", P)
bitmap = bind(cg, "CGBitmapContextCreate", P, P, L, L, L, L, P, U)
snapshot = bind(cg, "CGBitmapContextCreateImage", P, P)
fill_color = bind(cg, "CGContextSetRGBFillColor", None, P, D, D, D, D)
stroke_color = bind(cg, "CGContextSetRGBStrokeColor", None, P, D, D, D, D)
fill_rect = bind(cg, "CGContextFillRect", None, P, Rect)
dot = bind(cg, "CGContextFillEllipseInRect", None, P, Rect)
ring = bind(cg, "CGContextStrokeEllipseInRect", None, P, Rect)
pen = bind(cg, "CGContextSetLineWidth", None, P, D)
position = bind(cg, "CGContextSetTextPosition", None, P, D, D)
destination = bind(io, "CGImageDestinationCreateWithURL", P, P, P, L, P)
append_image = bind(io, "CGImageDestinationAddImage", None, P, P, P)
finish = bind(io, "CGImageDestinationFinalize", c.c_bool, P)
W, H = 1280, 720
NAVY, TEAL, PAPER = "112D42", "006D68", "FAF9F5"
TEXT, MUTED, GOLD = "203A49", "465F70", "F4BF66"
REG, BOLD, MATH = "PingFangTC-Regular", "PingFangTC-Semibold", "STIXTwoMath-Regular"


def string(text):
    return cfstr(None, text.encode(), 0x08000100)


def rgb(hex_value):
    return (*(x / 255 for x in bytes.fromhex(hex_value)), 1.0)


def block(ctx, x, top, width, height, color):
    fill_color(ctx, *rgb(color))
    fill_rect(ctx, Rect(x, H-top-height, width, height))


# The dictionary borrows these constant keys and live values; the attributed
# string copies its attributes. Use the current fill color for every glyph.
keys = (P * 3)(*(P.in_dll(ct, n).value for n in
                ("kCTFontAttributeName", "kCTForegroundColorFromContextAttributeName",
                 "kCTLanguageAttributeName")))
true = P.in_dll(cf, "kCFBooleanTrue").value
language, png = string("zh-Hant-TW"), string("public.png")
fonts = {}


def font(face, size):
    if (face, size) not in fonts:
        name = string(face)
        fonts[face, size] = font_new(name, size, None)
        release(name)
    return fonts[face, size]


@dataclass
class Line:
    ref: int
    width: float
    up: float
    down: float
    left: float

    def __del__(self):
        release(self.ref)


def wrap(text, face, size, width):
    """Use UTF-16 offsets throughout, including astral math symbols."""
    s = string(text)
    values = (P * 3)(font(face, size), true, language)
    attrs = dict_new(None, keys, values, 3, None, None)
    styled = attributed(None, s, attrs)
    ts = typesetter(styled)
    lines, start, end = [], 0, length(s)
    try:
        while start < end:
            n = suggest(ts, start, width)
            if n <= 0:
                n = cluster(ts, start, width)
            if n <= 0:
                raise ValueError("A single text cluster is wider than the text box")
            ref = make_line(ts, Range(start, n))
            advance = measure(ref, None, None, None)
            bounds = ink(ref, 8)  # kCTLineBoundsUseGlyphPathBounds
            left = min(0, bounds.x)
            right = max(advance, bounds.x + bounds.w)
            lines.append(Line(ref, right-left, max(size*.79, bounds.y+bounds.h),
                              max(size*.13, -bounds.y), left))
            start += n
    finally:
        for obj in (ts, styled, attrs, s):
            release(obj)
    return lines


def check_fonts(line):
    # A missing Unicode character may be drawn as an outlined LastResort box.
    # Inspect the actual shaped runs, including fonts chosen by CoreText.
    runs = glyph_runs(line)
    for i in range(array_count(runs)):
        attrs = run_attributes(array_item(runs, i))
        face = lookup(attrs, keys[0])
        if not face:
            continue
        name = font_name(face)
        buf = c.create_string_buffer(256)
        try:
            if to_utf8(name, buf, len(buf), 0x08000100) and b"lastresort" in buf.value.lower():
                raise ValueError("CoreText could not find a font for one or more characters")
        finally:
            release(name)


@dataclass
class Layout:
    lines: list
    gap: float

    @property
    def height(self):
        return sum(line.up+line.down for line in self.lines) + self.gap*max(0, len(self.lines)-1)

    def paint(self, ctx, x, top, color, center=0):
        fill_color(ctx, *rgb(color))
        for line in self.lines:
            check_fonts(line.ref)
            start = x + ((center-line.width)/2 if center else 0)
            position(ctx, start-line.left, H-top-line.up)
            draw_line(line.ref, ctx)
            top += line.up + line.down + self.gap


def fit(text, face, width, height, maximum, minimum, gap=.33, balance=False):
    for size in range(maximum, minimum-1, -1):
        lines = wrap(text, face, size, width-3)
        layout = Layout(lines, gap*size)
        if layout.height > height or any(line.width > width for line in lines):
            continue
        if balance and len(lines) > 1 and "\n" not in text:
            # Avoid a final line consisting of just a couple of characters.
            target = sum(line.width for line in lines)/len(lines)
            for extra in (.04, .10, .17, .25):
                if target*(1+extra) >= width-3:
                    break
                trial = Layout(wrap(text, face, size, target*(1+extra)), gap*size)
                if (len(trial.lines) == len(lines) and trial.height <= height
                        and all(line.width <= width for line in trial.lines)):
                    layout = trial
                    break
        return layout
    raise ValueError(f"Text will not fit {width}×{height} at {minimum}px: {text[:100]!r}")


def mark(ctx):
    # Concentric orbits form the academy mark, independent of study results.
    stroke_color(ctx, *rgb(TEAL))
    pen(ctx, 1.8)
    for r in (10, 19):
        ring(ctx, Rect(89-r, H-58-r, 2*r, 2*r))
    for x, y, r, color in [(89,58,4,TEAL),(104,46,4,"B46420"),(81,64,3,TEAL)]:
        fill_color(ctx, *rgb(color))
        dot(ctx, Rect(x-r, H-y-r, 2*r, 2*r))


def compose(ctx, scene, index, total):
    block(ctx, 0, 0, W, H, PAPER)
    mark(ctx)
    fit("小郭　理科講堂", BOLD, 202, 34, 26, 22).paint(ctx, 125, 45, NAVY)
    block(ctx, 335, 44, 2, 27, "B6CAC8")
    section = fit(scene["section"], BOLD, 693, 52, 25, 18)
    section.paint(ctx, 363, 58-section.height/2, TEAL)
    counter = fit(f"{index+1:02d}   /   {total:02d}", REG, 148, 30, 22, 16)
    counter.paint(ctx, 1210-counter.lines[0].width, 58-counter.height/2, MUTED)
    block(ctx, 70, 96, 1140, 4, "D5E3DF")
    block(ctx, 70, 96, max(4, round(1140*(index+1)/total)), 4, TEAL)

    eq = scene["equation"]
    formula = fit(eq, MATH, 1060, 150, 40, 20, .34, True) if eq else None
    panel_h = max(98, math.ceil(formula.height+50)) if formula else 0
    panel_top = 614-panel_h
    title_h = 143 if eq else 181
    title = fit(scene["title"], BOLD, 1140, title_h, 52 if eq else 58, 30, .23, True)
    bottom = panel_top-24 if eq else 604
    available = bottom-129-title.height-30
    body = fit(scene["body"], REG, 1138, available, 35 if eq else 39, 21, .43)
    spare = available-body.height
    top = 129 + spare*.35
    title.paint(ctx, 70, top, NAVY)
    body.paint(ctx, 71, top+title.height+30+min(20, spare*.12), TEXT)
    if formula:
        block(ctx, 70, panel_top, 1140, panel_h, NAVY)
        block(ctx, 70, panel_top, 7, panel_h, GOLD)
        formula.paint(ctx, 110, panel_top+(panel_h-formula.height)/2, "FFFFFF", 1060)

    block(ctx, 70, 641, 1140, 1, "BBCBCB")
    ident = fit(scene["id"], BOLD, 237, 44, 20, 14)
    ident.paint(ctx, 70, 673-ident.height/2, TEAL)
    footer = fit(scene["footer"], REG, 878, 46, 20, 14)
    footer.paint(ctx, 332, 673-footer.height/2, MUTED)


def save(ctx, target):
    buf = os.fsencode(target.resolve())
    url = file_url(None, buf, len(buf), False)
    dest = destination(url, png, 1, None)
    image = snapshot(ctx)
    if not dest or not image:
        raise OSError(f"Cannot initialize PNG output for {target}")
    try:
        append_image(dest, image, None)
        if not finish(dest):
            raise OSError(f"Cannot write {target}")
    finally:
        for obj in (image, dest, url):
            release(obj)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("scenes", type=Path)
    parser.add_argument("outputdir", type=Path)
    args = parser.parse_args()
    scenes = json.loads(args.scenes.read_text(encoding="utf-8-sig"))
    if not isinstance(scenes, list) or not scenes:
        parser.error("Expected a non-empty JSON array")
    args.outputdir.mkdir(parents=True, exist_ok=True)
    space = space_new()
    ctx = bitmap(None, W, H, 8, W*4, space, 5)  # RGB, unused last byte
    if not ctx:
        raise RuntimeError("Could not allocate the image buffer")
    try:
        for i, raw in enumerate(scenes):
            try:
                scene = {}
                for key in ("id", "section", "title", "body", "equation", "footer"):
                    value = raw[key]
                    if not isinstance(value, str) or "\0" in value:
                        raise ValueError(f"{key} must be a string without NUL")
                    scene[key] = unicodedata.normalize("NFC", value.strip()).replace("\r\n", "\n")
                compose(ctx, scene, i, len(scenes))
                save(ctx, args.outputdir / f"{i:04d}.png")
            except (KeyError, ValueError, TypeError, OSError) as error:
                parser.error(f"scene {i:04d}: {error}")
    finally:
        release(ctx)
        release(space)
    print(f"Rendered {len(scenes)} frames in {args.outputdir}")


if __name__ == "__main__":
    main()
