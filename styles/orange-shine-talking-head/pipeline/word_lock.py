"""Word Lock: find when every word is spoken, so captions land exactly on the voice.

align.method
  "forced"    (default, most exact) torchaudio MMS_FA forced alignment + uroman romanisation.
              Works for Burmese and mixed Burmese/English. Needs requirements-align.txt and
              downloads a ~1.2 GB model on first use.
  "waveform"  no model: line starts from edit/align.py, words spread by syllable
              count inside each line. Can be 0.1-0.2 s off.
align.times_file   use existing [[start, end], ...] (one per word, spoken order) instead.
align.line_spans   {"24": [47.0, 47.95]} force a line's spoken span where alignment drifted,
                   for example when the recording has speech that is not in the transcript.

Usage:  python -m pipeline.word_lock config.json      -> work/words.json
"""
import json
import re
import subprocess
import sys
import wave

from . import script
from edit import align as shared_align
from edit.common import load_config, resolve, syllables, work


def spread(toks, a, b):
    """Place words across [a, b] in proportion to their syllable counts."""
    n = [syllables(t["t"]) for t in toks]
    x = a
    for t, k in zip(toks, n):
        d = (b - a) * k / sum(n)
        t["s"], t["e"] = round(x, 3), round(x + max(0.02, d - 0.04), 3)
        x += d


def forced(cfg, toks):
    import numpy as np
    import torch
    import torchaudio
    import uroman

    wav = work(cfg, "voice.wav")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", resolve(cfg, cfg["video"]),
                    "-ac", "1", "-ar", "16000", wav], check=True)
    u = uroman.Uroman()

    def rom(s):
        return re.sub(r"[^a-z']", "", u.romanize_string(s).lower()) or "a"

    words = [rom(t["t"]) for t in toks]
    with wave.open(wav) as w:
        x = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32768
    wf = torch.from_numpy(x).unsqueeze(0)
    bundle = torchaudio.pipelines.MMS_FA
    model = bundle.get_model(with_star=False).eval()
    with torch.inference_mode():
        em, _ = model(wf)
    spans = bundle.get_aligner()(em[0], bundle.get_tokenizer()(words))
    ratio = wf.size(1) / em.size(1) / 16000
    for t, sp in zip(toks, spans):
        t["s"], t["e"] = round(sp[0].start * ratio, 3), round(sp[-1].end * ratio, 3)


def waveform(cfg, toks):
    timing = shared_align.align({**cfg, "lines": script.clean(cfg["lines"])})
    starts = timing["line_starts"] + [timing["speech_end"]]
    for li in range(1, len(starts)):
        spread([t for t in toks if t["line"] == li], starts[li - 1], starts[li])


def align(cfg):
    a = cfg.get("align", {})
    toks = script.parse(cfg["lines"])
    if a.get("times_file"):
        with open(resolve(cfg, a["times_file"]), encoding="utf-8") as f:
            times = json.load(f)
        if len(times) != len(toks):
            raise SystemExit(f"times_file has {len(times)} entries, the transcript has {len(toks)} words")
        for t, (s, e) in zip(toks, times):
            t["s"], t["e"] = s, e
    elif a.get("method", "forced") == "forced":
        forced(cfg, toks)
    else:
        waveform(cfg, toks)
    for li, (s, e) in a.get("line_spans", {}).items():
        spread([t for t in toks if t["line"] == int(li)], s, e)
    with open(work(cfg, "words.json"), "w", encoding="utf-8") as f:
        json.dump(toks, f, ensure_ascii=False, indent=1)
    return toks


class Anchors:
    """Drop-in for edit.align.Words, so edit.plan.make_resolver can place things on spoken words.
    side "s" = when the word starts, "e" = when it ends."""

    def __init__(self, toks, side="s"):
        self.toks, self.side = toks, side

    def line_start(self, i):
        ts = [t[self.side] for t in self.toks if t["line"] == i]
        if not ts:
            raise KeyError(f"no transcript line {i}")
        return min(ts) if self.side == "s" else max(ts)

    def onset(self, word, t0=0.0, t1=1e9):
        by_line = {}
        for t in self.toks:
            by_line.setdefault(t["line"], []).append(t)
        for ts in by_line.values():
            if not t0 - 0.05 <= ts[0]["s"] < t1:
                continue
            k = " ".join(t["t"] for t in ts).find(word)
            if k >= 0:
                k += 0 if self.side == "s" else len(word) - 1
                return [t for t in ts if t["at"] <= k][-1][self.side]
        raise KeyError(f"word not found in transcript lines: {word!r}")


if __name__ == "__main__":
    for t in align(load_config(sys.argv[1])):
        print(f"{t['line']:>3} {t['s']:7.2f} {t['e']:7.2f}  {'*' if t['key'] else ' '} {t['t']}")
