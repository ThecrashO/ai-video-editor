"""Shared helpers: config loading, easing, syllable counting."""
import json
import os
import re
import subprocess

FPS = 30
W, H = 1080, 1920


def load_config(path):
    with open(path, encoding="utf-8") as f:
        cfg = json.load(f)
    base = os.path.dirname(os.path.abspath(path))
    cfg["_base"] = base
    cfg.setdefault("workdir", "work")
    cfg["workdir"] = resolve(cfg, cfg["workdir"])
    os.makedirs(cfg["workdir"], exist_ok=True)
    return cfg


def resolve(cfg, p):
    """Resolve a path from the config relative to the config file."""
    if p is None or os.path.isabs(p):
        return p
    return os.path.join(cfg["_base"], p)


def work(cfg, name):
    return os.path.join(cfg["workdir"], name)


def sdr_filter(path):
    """ffmpeg filter that turns HDR video (HLG / PQ phone footage) into BT.709 SDR; "" for SDR sources."""
    data = json.loads(subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries",
                                      "stream=color_transfer", "-of", "json", path],
                                     capture_output=True, text=True, check=True).stdout)
    transfer = data["streams"][0].get("color_transfer")
    if transfer not in ("arib-std-b67", "smpte2084"):
        return ""
    return (f"zscale=tin={transfer}:min=bt2020nc:pin=bt2020:t=linear:npl=203,format=gbrpf32le,zscale=p=bt709,"
            "tonemap=mobius:param=0.6:desat=0,zscale=t=bt709:m=bt709:r=tv,format=yuv420p")


def clamp(x, lo=0.0, hi=1.0):
    return max(lo, min(hi, x))


def ease_in_out(x):
    """Cubic ease-in-out, 0..1 -> 0..1."""
    x = clamp(x)
    return 4 * x ** 3 if x < 0.5 else 1 - (-2 * x + 2) ** 3 / 2


def ease_out(x):
    x = clamp(x)
    return 1 - (1 - x) ** 3


def ease_out_back(x, k=1.4):
    x = clamp(x) - 1
    return 1 + (k + 1) * x ** 3 + k * x ** 2


# A Myanmar syllable starts at a consonant / independent vowel that is not
# killed by asat (U+103A) or stacked by virama (U+1039).
_MY_SYL = re.compile("[\u1000-\u1021\u1023-\u102A\u104C-\u104F](?![\u103A\u1039])")


def syllables(text):
    """Rough spoken-syllable count. Works for Myanmar and Latin text."""
    n = 0
    for w in text.split():
        if re.match("[A-Za-z]", w):
            n += max(1, len(re.findall("[aeiouy]+", w.lower())))
        else:
            n += len(_MY_SYL.findall(w))
    return max(n, 1)
