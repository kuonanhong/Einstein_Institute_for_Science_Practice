"""Verify chapter and caption timing against decoded local lecture media."""
import array
import concurrent.futures
import json
import re
import subprocess
from pathlib import Path

root = Path(__file__).resolve().parents[1]


def load(p):
    return json.loads((root / p).read_text())


def seconds(t):
    h, m, s = t.split(":")
    return int(h) * 3600 + int(m) * 60 + float(s)


def verify(row):
    key = row["id"]
    path = root / row["url"]
    probe = json.loads(
        subprocess.check_output(
            [
                "ffprobe",
                "-v",
                "error",
                "-show_streams",
                "-show_packets",
                "-show_entries",
                "stream=codec_type,codec_name,width,height,duration:packet=stream_index,pts_time",
                "-of",
                "json",
                path,
            ]
        )
    )
    v, a = probe["streams"]
    assert (v["codec_name"], a["codec_name"], v["width"], v["height"]) == (
        "h264",
        "aac",
        1280,
        808,
    ), key
    assert all(abs(float(x["duration"]) - row["seconds"]) < 0.1 for x in [v, a]), key
    pts = [float(p["pts_time"]) for p in probe["packets"] if p["stream_index"] == 0]
    cues = (root / "lectures" / f"{key}.vtt").read_text().strip().split("\n\n")
    assert cues.pop(0) == "WEBVTT" and len(pts) == len(cues) + 1, key
    transcript = (root / "lectures" / f"{key}.md").read_text()
    assert all(
        any(abs(c["start"] - t) < 0.001 for t in pts) for c in row["chapters"]
    ), key
    assert len(row["chapters"]) == 8 and key in transcript, key
    # Decode both streams. Test the actual audio in every caption interval.
    pcm = subprocess.check_output(
        [
            "ffmpeg",
            "-v",
            "error",
            "-xerror",
            "-threads",
            "1",
            "-i",
            path,
            "-map",
            "0:v",
            "-f",
            "null",
            "-",
            "-map",
            "0:a",
            "-ar",
            "8000",
            "-ac",
            "1",
            "-f",
            "s16le",
            "pipe:1",
        ]
    )
    # The null muxer writes no bytes.
    audio = array.array("h", pcm)
    for i, cue in enumerate(cues):
        stamp, body = cue.split("\n", 1)
        t, u = map(seconds, stamp.split(" --> "))
        assert (
            body.strip()
            and u > t
            and abs(pts[i] - t) < 0.001
            and abs(pts[i + 1] - u) < 0.001
        ), (key, i)
        samples = audio[round(t * 8000) : round(u * 8000) : 4]
        assert max(samples) > 100 and min(samples) < -100, (key, i, "silent")
    assert abs(pts[-1] - row["seconds"]) < 0.001, key
    return len(cues)


if __name__ == "__main__":
    rows = load("data/lecture-videos.json")
    assert [r["id"] for r in rows] == [f"G10-{i:03d}" for i in range(1, 54)]
    with concurrent.futures.ThreadPoolExecutor(3) as pool:
        count = sum(pool.map(verify, rows))
    print(
        len(rows),
        "films,",
        count,
        "audible cues,",
        sum(r["seconds"] for r in rows),
        "seconds",
    )
