"""Snap Jump Cut, part 1: remove every pause so there is no dead air.

ffmpeg silencedetect finds the pauses; each is cut out, keeping a tiny pad of
speech on both sides so no word is clipped. All edit times are written in
source seconds and moved onto the cut timeline with remap().

Usage:  python pipeline/jumpcut.py config.json    -> prints kept ranges
"""
import json
import os
import re
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # style folder: makes `edit` importable
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)

from edit.common import load_config, resolve, work  # noqa: E402


def duration(path):
    out = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", path],
                         capture_output=True, text=True, check=True).stdout
    return float(out.strip())


def find_keeps(cfg, fps):
    c = cfg.get("cut", {})
    src = resolve(cfg, cfg["video"])
    dur = duration(src)
    if not c.get("enabled", True):
        keeps = [(0.0, dur)]
    else:
        log = subprocess.run(["ffmpeg", "-hide_banner", "-i", src, "-af",
                              f"silencedetect=noise={c.get('silence_db', -35)}dB:d={c.get('min_silence', 0.2)}",
                              "-vn", "-f", "null", "-"], capture_output=True, text=True).stderr
        starts = [float(x) for x in re.findall(r"silence_start: (-?[\d.]+)", log)]
        ends = [float(x) for x in re.findall(r"silence_end: ([\d.]+)", log)]
        pad = c.get("pad", 0.06)
        if len(ends) < len(starts):  # some ffmpeg versions do not close a pause that runs to the end
            ends.append(dur)
        edge = 0.08                  # a pause this close to the start / end of the file touches it
        keeps, s = [], 0.0
        for a, b in zip(starts, ends):
            if a > edge and a + pad > s + 0.05:  # nothing is spoken before an opening pause
                keeps.append((s, a + pad))
            s = max(s, b - pad)
        if not ends or ends[-1] < dur - edge:    # nothing is spoken after a closing pause
            keeps.append((s, dur))
        if not keeps:
            raise SystemExit("No speech found: check the audio or raise cut.silence_db")
    keeps = [(round(a * fps) / fps, round(b * fps) / fps) for a, b in keeps if b - a > 1 / fps]
    with open(work(cfg, "keeps.json"), "w") as f:
        json.dump(keeps, f)
    return keeps


def remap(keeps):
    """Source time -> output time on the cut timeline (times inside a cut snap to its end)."""
    def m(t):
        acc = 0.0
        for a, b in keeps:
            if t < a:
                return acc
            if t <= b:
                return acc + (t - a)
            acc += b - a
        return acc
    return m


if __name__ == "__main__":
    cfg = load_config(sys.argv[1])
    k = find_keeps(cfg, cfg.get("output", {}).get("fps", 60))
    for a, b in k:
        print(f"{a:7.2f} - {b:7.2f}")
    print(f"{len(k)} pieces, {sum(b - a for a, b in k):.2f}s kept")
