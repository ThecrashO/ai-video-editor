"""Word Sync: find when each transcript line (and any word) is spoken, from the audio alone.

No speech recogniser is needed, so it works for languages Whisper handles
badly (e.g. Burmese). It uses two signals in the voice track:
  * syllable peaks in the loudness envelope, matched to syllable counts
    of each transcript line;
  * short pauses, which are preferred as line boundaries.
A dynamic-programming pass picks the line boundaries that best fit both.

Usage:  python -m edit.align config.json      -> work/timing.json
"""
import json
import subprocess
import sys
import wave

import numpy as np

from .common import load_config, resolve, syllables, work


def envelope(cfg):
    wav = work(cfg, "voice.wav")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", resolve(cfg, cfg["video"]),
                    "-ac", "1", "-ar", "16000", wav], check=True)
    w = wave.open(wav)
    x = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32768
    hop = 160  # 10 ms
    n = len(x) // hop
    e = np.sqrt((x[: n * hop].reshape(n, hop) ** 2).mean(1))
    db = 20 * np.log10(e + 1e-6)
    return np.convolve(db, np.ones(7) / 7, "same"), len(x) / 16000


def syllable_peaks(s, floor=-32):
    pk = [i for i in range(5, len(s) - 5) if s[i] == s[i - 4:i + 5].max() and s[i] > floor]
    out = []
    for i in pk:
        if out and i - out[-1] < 9:
            if s[i] > s[out[-1]]:
                out[-1] = i
        else:
            out.append(i)
    return out


def align(cfg):
    a = cfg.get("align", {})
    silence = a.get("silence_db", -36)
    s, dur = envelope(cfg)
    P = syllable_peaks(s, a.get("peak_floor_db", -32))
    lines = cfg["lines"]
    S = np.array([syllables(t) for t in lines])
    K = len(P) / S.sum()

    # speech start / end
    voiced = np.where(s > silence)[0]
    t_start = max(0.0, voiced[0] / 100 - 0.05)
    t_end = voiced[-1] / 100 + 0.05

    # boundary candidates: ends of pauses (strong) and loudness valleys (weak)
    q = s < silence
    cands, i = [], 0
    while i < len(q):
        if q[i]:
            j = i
            while j < len(q) and q[j]:
                j += 1
            if j - i >= 6:
                cands.append((j / 100 - 0.03, (j - i) / 100))
            i = j
        else:
            i += 1
    for i in range(10, len(s) - 10):
        if s[i] == s[i - 10:i + 11].min() and silence <= s[i] < -26:
            cands.append((i / 100, 0.0))
    cands = sorted(c for c in cands if t_start + 0.1 < c[0] < t_end - 0.1)
    ts = [t_start] + [c[0] for c in cands] + [t_end]
    st = [0] + [c[1] for c in cands] + [0]
    Pa = np.array(P) / 100

    def npk(x, y):
        return int(((Pa >= x) & (Pa < y)).sum())

    n, M, INF = len(ts), len(lines), 1e18
    dp = np.full((M + 1, n), INF)
    bk = np.zeros((M + 1, n), int)
    dp[0, 0] = 0
    for m in range(1, M + 1):
        for j in range(1, n):
            if (m == M) != (j == n - 1):
                continue
            e = S[m - 1] * K
            best, bi = INF, 0
            for i in range(j):
                if dp[m - 1, i] >= INF:
                    continue
                v = dp[m - 1, i] + (npk(ts[i], ts[j]) - e) ** 2 / e - 6 * st[j] * (m < M)
                if v < best:
                    best, bi = v, i
            dp[m, j], bk[m, j] = best, bi
    j, idx = n - 1, []
    for m in range(M, 0, -1):
        idx.append(j)
        j = bk[m, j]
    bounds = [ts[0]] + [ts[x] for x in reversed(idx)]
    timing = {"line_starts": [round(x, 2) for x in bounds[:-1]], "speech_end": round(t_end, 2),
              "duration": round(dur, 3), "peaks": P, "lines": lines}
    np.save(work(cfg, "env.npy"), s)
    with open(work(cfg, "timing.json"), "w", encoding="utf-8") as f:
        json.dump(timing, f, ensure_ascii=False)
    return timing


class Words:
    """Look up when a word inside a line is spoken."""

    def __init__(self, cfg):
        with open(work(cfg, "timing.json"), encoding="utf-8") as f:
            self.t = json.load(f)
        self.s = np.load(work(cfg, "env.npy"))
        self.L = self.t["lines"]
        self.F = self.t["line_starts"] + [self.t["speech_end"]]

    def line_start(self, i):
        """1-based line number -> start time; i = len(lines)+1 -> speech end."""
        return self.F[i - 1]

    def onset(self, word, t0=0.0, t1=1e9):
        """Time `word` is spoken, searching lines that start in [t0, t1)."""
        for li, text in enumerate(self.L):
            a, b = self.F[li], self.F[li + 1]
            if not (a >= t0 - 0.05 and a < t1 - 0.05 and word in text):
                continue
            k = text.find(word)
            before = syllables(text[:k]) if k > 0 and text[:k].strip() else 0
            if before == 0:
                return round(a, 2)
            pp = [p / 100 for p in self.t["peaks"] if a * 100 <= p < b * 100]
            n = syllables(text)
            if not pp:
                return round(a + (b - a) * before / n, 2)
            i = min(len(pp) - 1, int(round(before / n * len(pp))))
            lo = pp[i - 1] if i > 0 else a
            hi = pp[i]
            i0, i1 = int(lo * 100), int(hi * 100)
            v = (i0 + int(np.argmin(self.s[i0:i1 + 1]))) / 100 if i1 > i0 else hi
            return round(max(a, v), 2)
        raise KeyError(f"word not found in transcript lines: {word!r}")


if __name__ == "__main__":
    cfg = load_config(sys.argv[1])
    t = align(cfg)
    for i, (a, line) in enumerate(zip(t["line_starts"], t["lines"]), 1):
        print(f"{i:>3} {a:7.2f}  {line}")
