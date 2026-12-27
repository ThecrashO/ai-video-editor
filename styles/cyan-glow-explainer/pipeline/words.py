"""Word Lock Sync: find when each keyword is spoken, so captions and motion land on the word.

Two timing sources, best first:
  1. faster-whisper (large-v3, word timestamps). Reliable for the English keywords
     inside Burmese speech ("Region", "Payment", "Settings").
  2. The shared waveform aligner (edit/align.py): line starts from syllable peaks
     and pauses, then a word's position inside its line. Used for Burmese words,
     and for whole clips when whisper is not installed or cannot read the clip.
SRT timestamps are never used: they lagged the speech by up to 1.5 s.

Usage:  python pipeline/words.py config.json      -> prints keyword onsets
"""
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # style folder: makes `edit` importable
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)

from edit import align as shared_align  # noqa: E402
from edit.align import Words as LineWords  # noqa: E402
from edit.common import load_config, resolve, work  # noqa: E402


def _norm(s):
    return re.sub(r"[^a-z0-9]", "", s.lower())


def cache_key(cfg):
    """Changes whenever the source video or the whisper settings change."""
    src = os.path.abspath(resolve(cfg, cfg["video"]))
    st = os.stat(src)
    w = cfg.get("whisper", {})
    return [src, st.st_size, st.st_mtime_ns, w.get("model", "large-v3"), w.get("language", "my"),
            w.get("min_latin_words", 2)]


def whisper_words(cfg):
    """Word timestamps from faster-whisper, cached in work/words.json until the video or model changes. [] if unavailable."""
    w = cfg.get("whisper", {})
    if not w.get("enabled", True):
        return []
    cache, key = work(cfg, "words.json"), cache_key(cfg)
    if os.path.exists(cache):
        with open(cache, encoding="utf-8") as f:
            old = json.load(f)
        if isinstance(old, dict) and old.get("key") == key:
            return old["words"]
    try:
        from faster_whisper import WhisperModel
    except ImportError:
        print("faster-whisper not installed: timing every word from the waveform")
        return []
    model = WhisperModel(w.get("model", "large-v3"), device="cpu", compute_type="int8")
    segs, _ = model.transcribe(resolve(cfg, cfg["video"]), language=w.get("language", "my"),
                               word_timestamps=True, beam_size=5)
    out = [{"w": x.word.strip(), "s": round(x.start, 2), "e": round(x.end, 2)}
           for s in segs for x in (s.words or [])]
    latin = sum(1 for x in out if re.search("[A-Za-z]", x["w"]))
    if latin < w.get("min_latin_words", 2):
        print("whisper could not read this clip: timing every word from the waveform")
        out = []
    with open(cache, "w", encoding="utf-8") as f:
        json.dump({"key": key, "words": out}, f, ensure_ascii=False)
    return out


class SpokenWords:
    """Same interface as edit.align.Words (line_start, onset), so edit.plan's resolver works on it."""

    def __init__(self, cfg):
        shared_align.align(cfg)
        self.lines = LineWords(cfg)
        self.t, self.L = self.lines.t, self.lines.L
        self.ww = whisper_words(cfg)

    def line_start(self, i):
        return self.lines.line_start(i)

    def onset(self, word, t0=0.0, t1=1e9):
        if self.ww and re.search("[A-Za-z0-9]", word):
            first = _norm(word.split()[0])
            for x in self.ww:
                if t0 - 0.3 <= x["s"] < t1 and first and _norm(x["w"]).startswith(first):
                    return x["s"]
        return self.lines.onset(word, t0, t1)


if __name__ == "__main__":
    cfg = load_config(sys.argv[1])
    sw = SpokenWords(cfg)
    for i, line in enumerate(sw.L, 1):
        print(f"{i:>3} {sw.line_start(i):7.2f}  {line}")
    print("whisper words:", len(sw.ww))
