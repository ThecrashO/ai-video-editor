"""Voice, an original film score that opens on the turn, and a few effects, mixed to work/mix.wav. All synthesised here."""
import math
import os
import subprocess
import wave

import numpy as np
from scipy.signal import lfilter

from plan import resolve

SR = 48000


def T(d):
    return np.arange(int(d * SR)) / SR


def add(o, s, at, g=1.0):
    i = int(at * SR)
    s = s[:max(0, len(o) - i)]
    o[i:i + len(s)] += s * g


def save(path, x):
    with wave.open(path, "w") as w:
        w.setparams((1, 2, SR, 0, "NONE", ""))
        w.writeframes((np.clip(x, -1, 1) * 32767).astype("<i2").tobytes())
    return path


def hz(n):
    return 440 * 2 ** ((n - 69) / 12)


def soft(x, cut):
    a = math.exp(-2 * math.pi * cut / SR)
    for _ in range(2):
        x = lfilter([1 - a], [1, -a], x)
    return x


def strings(notes, d, attack, release, bright, r):
    u, o = T(d), np.zeros(len(T(d)))
    for n in notes:
        for det in (-.06, .05, 0):
            f, ph = hz(n + det), r.uniform(0, 6)
            o += sum(np.sin(2 * np.pi * f * k * u + ph * k) / k ** 1.4 for k in range(1, 7))
    return soft(o, bright) * np.minimum(1, u / attack) * np.minimum(1, (d - u) / release) / len(notes)


def piano(n, d=2.2):
    u, f = T(d), hz(n)
    return sum(a * np.sin(2 * np.pi * f * k * u * (1 + .0004 * k * k)) * np.exp(-u * (1.1 + k * .9))
               for k, a in ((1, 1), (2, .45), (3, .2), (4, .1), (5, .05))) * np.minimum(1, u / .004)


def drum(d=1.2):
    u = T(d)
    return np.sin(2 * np.pi * (44 * u + 6 * (1 - np.exp(-u / .04)))) * np.exp(-u / .28)


NIGHT = [[33, 45, 52, 57], [29, 41, 48, 57, 60]]                                   # Am, F
DAWN = [([36, 48, 55, 60, 64, 67], (60, 64, 67, 72, 76, 72, 67, 64)),              # C
        ([31, 43, 55, 59, 62, 67], (62, 67, 71, 74, 79, 74, 71, 67)),              # G
        ([33, 45, 57, 60, 64, 69], (57, 64, 69, 72, 76, 72, 69, 64)),              # Am
        ([29, 41, 53, 60, 65, 69], (57, 60, 65, 69, 72, 69, 65, 60))]              # F


def score(plan, r):
    """Low strings and single notes at night, a breath before the turn, then full strings, piano and drums."""
    dur, turn = plan["duration"], plan["turn"]
    m, i = np.zeros(int(dur * SR)), 0
    while i * 3.3 < turn - .8:
        s = i * 3.3
        d = min(3.6, turn - s + .08)
        add(m, strings(NIGHT[i % 2], d, 1.0 if i == 0 else .6, .45, 420 + 100 * (i % 2), r), s, .55 if i == 0 else .5)
        i += 1
    i = 0
    while turn + i * 2.2 < dur - 1:
        s = turn + i * 2.2
        notes, arp = DAWN[i % 4]
        add(m, strings(notes, min(2.6, dur - s - .18), .25 if i == 0 else .4, .7, 1900 if i == 0 else 1700, r), s, .85 if i == 0 else .75)
        for k, n in enumerate(arp):
            if s + k * .275 < dur - .95:
                add(m, piano(n), s + .05 + k * .275, .30)
        add(m, drum(), s, .8 if i == 0 else .48)
        if s + 1.1 < dur - 1:
            add(m, drum(), s + 1.1, .4)
        i += 1
    add(m, strings([36, 48, 55, 60, 64, 72], min(1.2, dur - turn), .3, .5, 1500, r), max(turn, dur - .88), .6)
    s = 0
    while s < turn - 1.2:
        for at, n in ((.3, 57), (1.35, 64), (2.3, 60), (3.5, 53)):
            if s + at < turn - 1.2:
                add(m, piano(n, 2.6), s + at, .22)
        s += 4.6
    t = np.arange(len(m)) / SR
    m *= np.clip((dur - t) / .7, 0, 1)
    a, b = int(max(0, turn - .32) * SR), int(turn * SR)
    m[a:b] *= np.linspace(1, .12, b - a)
    return m / np.abs(m).max() * .85


def effects(plan, r):
    turn, fx = plan["turn"], np.zeros(int(plan["duration"] * SR))
    u = T(1.6)
    add(fx, np.sin(2 * np.pi * (38 * u + 9 * (1 - np.exp(-u / .06)))) * np.exp(-u / .42) * np.minimum(1, u / .004), 0, .75)
    for s in plan["shots"]:
        if s["scene"] == "trend":  # the screen lights up
            u = T(.7)
            add(fx, (np.sin(2 * np.pi * (300 * u + 420 * u * u)) + .5 * np.sin(2 * np.pi * (450 * u + 630 * u * u)))
                * np.clip(np.sin(np.pi * u / .7), 0, 1) ** 1.5, s["start"], .13)
        if s["scene"] == "consumer":  # a phone buzzing on the bed
            for k in range(2):
                u = T(.16)
                add(fx, np.sign(np.sin(2 * np.pi * 150 * u)) * .5 * np.sin(np.pi * u / .16), s["start"] + .12 + k * .24, .10)
    d = min(.72, turn)
    if d > .2:  # breath in before the turn
        n = r.standard_normal(int(d * SR))
        w, o = len(n) // 8, np.zeros(len(n))
        for i in range(8):
            c = slice(i * w, (i + 1) * w if i < 7 else len(n))
            o[c] = (n - soft(n, 900 + 4100 * i / 8))[c]
        add(fx, o / np.abs(o).max() * (np.arange(len(n)) / len(n)) ** 2.4, turn - d, .34)
    u = T(1.5)
    add(fx, sum(np.sin(2 * np.pi * hz(n) * u) * np.exp(-u / (.5 - .05 * i)) for i, n in enumerate((84, 88, 91, 96)))
        * np.minimum(1, u / .01), turn, .10)
    return np.clip(soft(fx, 9000), -1, 1)


def voice(cfg, plan):
    raw = os.path.join(cfg["workdir"], "full.wav")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", resolve(cfg, cfg["video"]), "-vn", "-af",
                    "highpass=f=80,afftdn=nr=8:nf=-45", "-ac", "1", "-ar", str(SR), "-c:a", "pcm_s16le", raw], check=True)
    with wave.open(raw) as w:
        x = np.frombuffer(w.readframes(w.getnframes()), "<i2").astype(float) / 32768

    def quiet(t):  # move each cut to the quietest point within 0.05 s, so no word is clipped
        c = [u for u in np.arange(t - .05, t + .05, .005) if .005 <= u <= len(x) / SR - .005]
        return min(c, key=lambda u: float((x[int(u * SR) - 240:int(u * SR) + 240] ** 2).mean())) if c else t

    o, f = np.zeros(int(plan["duration"] * SR)), int(.012 * SR)
    for s in plan["segments"]:
        a, b = quiet(s["in"]), quiet(s["out"])
        c = x[int(a * SR):int(b * SR)].copy()
        if len(c) < 2 * f:
            raise SystemExit(f"segment {s['in']}-{s['out']} is outside the video")
        c[:f] *= np.linspace(0, 1, f)
        c[-f:] *= np.linspace(1, 0, f)
        add(o, c, max(0, s["at"] + a - s["in"]))
    return o


def mix(cfg, plan):
    w, dur, a, r = cfg["workdir"], plan["duration"], cfg.get("audio", {}), np.random.default_rng(8)
    own = score(plan, r)
    music = resolve(cfg, a["music_file"]) if a.get("music_file") else save(os.path.join(w, "score.wav"), own)
    out = os.path.join(w, "mix.wav")
    graph = (f"[0:a]loudnorm=I={a.get('voice_lufs', -16.5)}:TP=-2:LRA=7,aresample=48000,asplit=2[v][k];"
             f"[1:a]aresample=48000,aformat=channel_layouts=mono,volume={a.get('music_db', -12)}dB[b];"
             "[b][k]sidechaincompress=threshold=0.04:ratio=3.5:attack=20:release=300[d];"
             f"[2:a]volume={a.get('sfx_db', -5)}dB[f];[v][d][f]amix=inputs=3:duration=first:normalize=0,"
             f"alimiter=limit=0.84:level=0:latency=1,pan=stereo|c0=c0|c1=c0,atrim=duration={dur}[a]")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", save(os.path.join(w, "voice.wav"), voice(cfg, plan)),
                    "-stream_loop", "-1", "-i", music, "-i", save(os.path.join(w, "fx.wav"), effects(plan, r)),
                    "-filter_complex", graph, "-map", "[a]", out], check=True)
    return out
