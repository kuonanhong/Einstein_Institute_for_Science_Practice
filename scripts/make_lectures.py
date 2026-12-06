"""Build G10 narrated lessons on macOS. See docs/lecture-production.md."""
import argparse, json, re, subprocess, sys, wave, math, unicodedata, hashlib
from pathlib import Path
from concurrent.futures import ProcessPoolExecutor
import numpy as np
import sherpa_onnx as so
from opencc import OpenCC
import cn2an
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "lectures"
SITE = "https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/"


def dump(p, x):
    p.write_text(json.dumps(x, ensure_ascii=False, indent=2) + "\n")


def read(p):
    return json.loads(p.read_text())


def sentence(t):
    return t.strip().rstrip("。；，：") + ("" if t.strip().endswith(("？", "！")) else "。")


def chunks(t, n):
    # Prefer whole clauses and never split an ordinary decimal at its point.
    t = " ".join(t.split())
    while len(t) > n:
        cuts = [j + 1 for j, c in enumerate(t[:n]) if c in "。？！；，、：, " and j >= n // 3]
        k = cuts[-1] if cuts else n
        while k > n // 2 and re.match(r"[\d.]", t[k - 1]) and re.match(r"[\d.%]", t[k]):
            k -= 1
        yield t[:k].strip()
        t = t[k:].strip()
    if t:
        yield t


def scenes(d, hook):
    k = d["knowledgeCard"]
    p = next(s for s in d["sources"] if s["type"] in ("paper", "preprint"))
    out = []

    def add(sec, title, body, eq="", say=None):
        pieces = list(chunks(body, 134))
        for j, b in enumerate(pieces):
            out.append(
                dict(
                    id=d["id"],
                    section=sec,
                    title=title,
                    body=b,
                    equation=eq,
                    footer=d["institutionName"]
                    + "   ·   "
                    + str(p["year"])
                    + "   ·   "
                    + (p.get("doi") or p["url"]),
                    say=(
                        say if say is not None and (len(pieces) == 1 or j == 0) else b
                    ),
                )
            )

    add("研究問題", d["title"], hook, say="歡迎來到小郭的論文研讀。" + sentence(d["title"]) + hook)
    add("研究證據", "論文的主要發現", d["summary"])
    steps = d["derivation"]
    notes = next(
        x[d["id"]]
        for f in (ROOT / "data").glob("lecture-*.json")
        if isinstance((x := read(f)), dict) and d["id"] in x
    )
    assert len(notes) == len(steps)
    for i, s in enumerate(steps):
        a = s["assumptions"]
        a = a if isinstance(a, str) else "、".join(a)
        b = sentence(s["reason"]) + "成立條件是，" + sentence(a)
        add(
            "逐步推導",
            s["title"],
            b,
            s["equation"],
            "第" + str(i + 1) + "步，" + sentence(s["title"]) + notes[i],
        )
    r = d["reproduction"]
    add(
        "數值核對",
        "從哪些輸入開始？",
        r["inputs"],
        say="接著做局部核算。"
        + (
            "使用公開的逐冰川清冊，先核對版本和檔案，再按照作者列出的模型重新估計。"
            if d["id"] == "G10-052"
            else r["inputs"]
        ),
    )
    add("數值核對", "核算結果與適用範圍", r["tableCheck"]["summary"])
    extra = d["results"][-1]["claim"]
    if extra not in d["summary"] and extra not in r["tableCheck"]["summary"]:
        add("數值核對", "回到這篇研究", extra)
    if d["id"] == "G10-052":
        add("數值核對", "獨立重擬得到什麼？", d["results"][3]["claim"])
    add("證據限制", "哪些結論還不能確定？", k["boundary"])
    add("延伸研究", "下一個可以檢驗的問題", d["openQuestions"][0]["question"])
    add(
        "自我測驗",
        "先暫停，試著自己回答",
        k["recallQuestion"],
        say="現在請試著自己回答。" + sentence(k["recallQuestion"]) + "可以先暫停影片，寫下你的理由。",
    )
    add(
        "解答與來源",
        "核對你的推理",
        k["recallAnswer"],
        say=sentence(k["recallAnswer"]) + "完整推導、核算程式和原始論文連結，都收在這篇的小郭知識卡與研究導讀。",
    )
    return out


cc = OpenCC("t2s")
words = {
    "GHz": "吉赫茲",
    "MHz": "百萬赫茲",
    "kHz": "千赫茲",
    "Hz": "赫茲",
    "μm": "微米",
    "nm": "奈米",
    "mm": "毫米",
    "km": "公里",
    "cm": "公分",
    "ms": "毫秒",
    "ns": "奈秒",
    "meV": "毫電子伏特",
    "eV": "電子伏特",
    "dB": "分貝",
    "Pa": "帕斯卡",
    "GtC": "十億噸碳",
    "log": "對數",
    "ln": "自然對數",
    "sin": "正弦",
    "cos": "餘弦",
    "exp": "指數",
    "AI": "人工智慧",
    "Ramsey": "拉姆齊",
    "Wald": "瓦爾德",
    "Jordan": "喬丹",
    "Stark": "史塔克",
    "Haar": "哈爾",
    "Hann": "漢寧",
    "Python": "派森",
    "Fig": "圖",
    "LDPC": "低密度同位檢查",
    "CSS": "西艾斯艾斯",
    "DOI": "論文識別碼",
    "GitHub": "程式庫",
    "GHGSat": "溫室氣體衛星",
    "XRISM": "艾克斯射線觀測衛星",
    "check.py": "核算程式",
    "refit.R": "重擬程式",
    "glacier.vel.count": "流速像素數",
    "glacier.thick.count": "厚度像素數",
    "µm": "微米",
}
letters = dict(
    zip(
        "abcdefghijklmnopqrstuvwxyz",
        "欸 比 西 迪 伊 艾夫 吉 艾尺 愛 傑 開 艾爾 艾姆 恩 歐 皮 丘 阿爾 艾斯 提 優 維 達布留 艾克斯 歪 澤".split(),
    )
)
symbols = {
    "≈": "約為",
    "≃": "約為",
    "∼": "約為",
    "→": "趨向",
    "≥": "大於或等於",
    "≤": "小於或等於",
    "≠": "不等於",
    "±": "正負",
    "−": "負",
    "×": "乘以",
    "÷": "除以",
    "/": "除以",
    "=": "等於",
    "+": "加",
    ">": "大於",
    "<": "小於",
    "²": "平方",
    "³": "立方",
    "√": "根號",
    "π": "派",
    "Δ": "德爾塔",
    "δ": "德爾塔",
    "α": "阿爾法",
    "β": "貝塔",
    "γ": "伽瑪",
    "θ": "西塔",
    "λ": "蘭姆達",
    "σ": "西格瑪",
    "τ": "陶",
    "ρ": "柔",
    "μ": "繆",
    "Ω": "歐米伽",
    "ω": "歐米伽",
    "η": "伊塔",
    "ε": "艾普西隆",
    "κ": "卡帕",
    "∞": "無窮大",
    "°": "度",
    "∝": "正比於",
    "Σ": "加總",
    "∫": "積分",
    "^": "的次方",
    "–": "到",
    "~": "約",
    "%": "百分比",
}
words.update(
    {
        "DONET": "海底觀測網",
        "Arase": "荒瀨衛星",
        "Zenodo": "公開資料庫",
        "Poisson": "卜瓦松",
        "Titan": "泰坦",
        "mediaTUM": "慕尼黑大學資料庫",
        "HadCRUT": "全球溫度資料",
        "Source Data": "原始資料",
        "SlipSolve": "斷層滑移求解",
        "SeisSol": "地震波模擬",
        "This study": "本研究",
        "Swift": "雨燕衛星",
        "ATLAS": "阿特拉斯",
        "Dryad": "公開資料庫",
        "Liouvillian": "李烏維爾生成元",
        "GaAs": "砷化鎵",
        "InGaAs": "砷化銦鎵",
        "NASA": "美國太空總署",
        "Nature": "自然期刊",
        "Science": "科學期刊",
        "GHz": "吉赫茲",
    }
)


def speak(t):
    t = (
        t.replace("471(50)", "四百七十一，誤差五十")
        .replace("291(28)", "二百九十一，誤差二十八")
        .replace("3I/ATLAS", "第三號星際天體阿特拉斯")
    )
    t = re.sub(r"[a-f0-9]{20,}", "檔案校驗碼", t)
    t = re.sub(r"https?://[^，。\s]+", "文末來源", t)
    t = re.sub(r"(?<=\d),(?=\d{3}(?:\D|$))", "", t)
    t = re.sub(r"([0-9.]+)%", r"百分之\1", t)
    t = re.sub(r"(?<=\d)\s*[-−]\s*(?=\d)", "減", t)
    t = re.sub(r"(?<![a-zA-Z])-([0-9])", r"負\1", t)
    t = re.sub(
        r"10([⁻⁰¹²³⁴⁵⁶⁷⁸⁹]+)",
        lambda m: "十的" + unicodedata.normalize("NFKC", m[1]).replace("−", "負") + "次方",
        t,
    )
    for key in sorted(words, key=len, reverse=True):
        t = re.sub(r"(?<![A-Za-z])" + re.escape(key) + r"(?![A-Za-z])", words[key], t)
    t = unicodedata.normalize("NFKC", "".join(symbols.get(c, c) for c in t))
    t = re.sub(
        r"\d+(?:\.\d+)?", lambda m: cn2an.an2cn(m[0]) if len(m[0]) < 16 else "一組數值", t
    )
    t = re.sub(
        r"[A-Za-z]+",
        lambda m: "".join(letters[c] for c in m[0].lower())
        if len(m[0]) <= 4
        else "圖中的專有名詞",
        t,
    )
    t = cc.convert(t).replace("；", "，")
    return re.sub("[^一-鿿，。？！、,!?]", "", t).strip("，,、")


tts = None


def voice(model, t):
    global tts
    if tts is None:
        v = so.OfflineTtsVitsModelConfig(
            model=str(model / "model.onnx"),
            tokens=str(model / "tokens.txt"),
            lexicon=str(model / "lexicon.txt"),
            noise_scale=0.45,
            noise_scale_w=0.45,
        )
        tts = so.OfflineTts(
            so.OfflineTtsConfig(model=so.OfflineTtsModelConfig(vits=v, num_threads=1))
        )
    a = tts.generate(t, sid=3, speed=0.96)
    x = np.asarray(a.samples, dtype=float)
    if (
        a.sample_rate != 8000
        or len(x) < 800
        or not np.isfinite(x).all()
        or np.max(abs(x)) < 0.005
    ):
        raise ValueError(("audio", t, a.sample_rate, len(x)))
    return np.int16(x * (27500 / np.max(abs(x))))


def clock(ms):
    s, m = divmod(ms, 1000)
    h, s = divmod(s, 3600)
    m0, s = divmod(s, 60)
    return f"{h:02}:{m0:02}:{s:02}.{m:03}"


def run(*a):
    subprocess.run(a, check=True)


def render(args):
    d, hook, model, tmp = args
    id = d["id"]
    dir = tmp / id
    dir.mkdir(exist_ok=True, parents=True)
    slides = scenes(d, hook)
    dump(dir / "scenes.json", slides)
    run(sys.executable, ROOT / "scripts/lecture_frames.py", dir / "scenes.json", dir)
    font = ImageFont.truetype("/System/Library/Fonts/STHeiti Medium.ttc", 32)
    vtt = ["WEBVTT", ""]
    chap = []
    md = [
        "# " + d["title"],
        "",
        "小郭論文研讀 · 中文合成旁白 · 繁體字幕",
        "",
        f"[影片]({SITE}lectures/{id}.mp4) · [完整研究導讀]({SITE}#/frontier/{id}) · [自測卡]({SITE}#/cards/{id})",
        "",
    ]
    timeline = []
    ms = 0
    spoken = []
    with wave.open(str(dir / "voice.wav"), "wb") as w:
        w.setparams((1, 2, 8000, 0, "NONE", ""))
        for i, s in enumerate(slides):
            if not chap or chap[-1]["title"] != s["section"]:
                chap.append(dict(title=s["section"], start=ms / 1000))
            md.extend(["## " + clock(ms)[:8] + "　" + s["title"], "", s["say"], ""])
            if s["equation"]:
                md.extend(
                    ["畫面公式", "", "    " + s["equation"].replace("\n", "\n    "), ""]
                )
            frame = Image.new("RGB", (1280, 808), "#102535")
            frame.paste(Image.open(dir / f"{i:04}.png"), (0, 0))
            cues = list(chunks(s["say"], 35))
            for j, cue in enumerate(cues):
                t = speak(cue)
                if not re.search("[一-鿿]", t):
                    t = "請看畫面上的式子"
                spoken.append((cue, t))
                cache = dir / (hashlib.sha256(t.encode()).hexdigest() + ".pcm")
                if not cache.exists():
                    cache.write_bytes(voice(model, t).tobytes())
                pcm = cache.read_bytes()
                pause = (
                    240
                    if j < len(cues) - 1
                    else (3300 if s["section"] == "自我測驗" else 650)
                )
                dur = 40 * math.ceil((len(pcm) / 16 + pause) / 40)
                w.writeframes(pcm + bytes(dur * 16 - len(pcm)))
                vtt.extend(
                    [
                        clock(ms) + " --> " + clock(ms + dur),
                        cue.replace("&", "&amp;")
                        .replace("<", "&lt;")
                        .replace(">", "&gt;"),
                        "",
                    ]
                )
                im = frame.copy()
                draw = ImageDraw.Draw(im)
                f = font
                if draw.textlength(cue, font=f) > 1210:
                    f = font.font_variant(size=28)
                draw.text((640, 762), cue, font=f, anchor="mm", fill="white")
                name = f"cue{len(spoken):04}.png"
                im.save(dir / name, compress_level=1)
                timeline.extend(["file '" + name + "'", f"duration {dur/1000:.3f}"])
                ms += dur
    dump(dir / "pronunciation.json", spoken)
    (dir / "timeline.txt").write_text("\n".join(timeline + [timeline[-2]]) + "\n")
    md += ["## 原文與查讀範圍", ""]
    for src in d["sources"]:
        md += [
            "- [" + src["title"] + "](" + src["url"] + ")　" + src["verificationScope"]
        ]
    md += ["", "旁白由本機合成，外文、符號與數式請對照畫面與原文。核算僅限導讀標明的資料和假設。", ""]
    (OUT / (id + ".md")).write_text("\n".join(md))
    (OUT / (id + ".vtt")).write_text("\n".join(vtt))
    target = OUT / (id + ".mp4")
    run(
        "ffmpeg",
        "-loglevel",
        "error",
        "-y",
        "-f",
        "concat",
        "-safe",
        "0",
        "-i",
        dir / "timeline.txt",
        "-i",
        dir / "voice.wav",
        "-fps_mode",
        "vfr",
        "-c:v",
        "libx264",
        "-threads",
        "2",
        "-preset",
        "fast",
        "-crf",
        "20",
        "-pix_fmt",
        "yuv420p",
        "-bf",
        "0",
        "-c:a",
        "aac",
        "-ar",
        "16000",
        "-b:a",
        "40k",
        "-movflags",
        "+faststart",
        target,
    )
    record = dict(
        id=id, url="lectures/" + target.name, seconds=ms / 1000, chapters=chap
    )
    dump(dir / "record.json", record)
    print(id, ms / 1000, len(spoken), target.stat().st_size, flush=True)
    return record


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("model", type=Path)
    parser.add_argument("work", type=Path)
    parser.add_argument("--jobs", type=int, default=3)
    parser.add_argument("--ids", nargs="*")
    a = parser.parse_args()
    OUT.mkdir(exist_ok=True)
    ds = sorted(
        [
            d
            for d in read(ROOT / "exports/frontier-dossiers.json")
            if d["id"].startswith("G10-")
        ],
        key=lambda d: d["id"],
    )
    hooks = (ROOT / "data/lecture-prompts.txt").read_text().splitlines()
    jobs = [
        (d, h, a.model.resolve(), a.work.resolve())
        for d, h in zip(ds, hooks, strict=True)
        if not a.ids or d["id"] in a.ids
    ]
    failed = []
    with ProcessPoolExecutor(a.jobs) as pool:
        pending = [(j[0]["id"], pool.submit(render, j)) for j in jobs]
        for key, f in pending:
            try:
                f.result()
            except Exception as exc:
                print("FAILED", key, repr(exc), flush=True)
                failed.append(key)
    if failed:
        raise SystemExit("Retry " + str(failed))
    if not a.ids:
        dump(
            ROOT / "data/lecture-videos.json",
            [read(a.work / d["id"] / "record.json") for d in ds],
        )
