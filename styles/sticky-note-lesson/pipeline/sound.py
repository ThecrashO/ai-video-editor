"""Voice, an original marimba-like instrumental and the sound effects, mixed to work/mix.wav.

Everything except the voice is synthesised here, so no licensed audio is involved.
"""
import os
import subprocess
import wave

import numpy as np

from plan import resolve

SR = 48000


def hz(m):
    return 440 * 2 ** ((m - 69) / 12)


def tt(d):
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


def pluck(n, d=0.5):
    t, f = tt(d), hz(n)
    return (np.sin(2 * np.pi * f * t) * np.exp(-t / .16)
            + .35 * np.sin(2 * np.pi * 4 * f * t) * np.exp(-t / .04)) * np.minimum(1, t / .003)


def bed(dur):
    """Bright plucks, soft bass and a light shaker: F C Dm Bb at 108 BPM, ending on a held chord."""
    o, bt = np.zeros(int(dur * SR)), 60 / 108
    chords = [[65, 69, 72], [60, 64, 67], [62, 65, 69], [58, 62, 65]]
    pat = [0, 1, 2, 1, 0, 2, 1, 2]
    i = 0
    while i * bt <= dur - 0.8:
        c, b = chords[(i // 4) % 4], i * bt
        for h in (0, .5):
            add(o, pluck(c[pat[(2 * i + int(h * 2)) % 8]] + 12), b + h * bt, .30 if h else .42)
        if i % 2 == 0:
            add(o, pluck(c[0] - 12, .9), b, .5)
        t = tt(.05)
        add(o, np.random.default_rng(i).standard_normal(len(t)) * np.exp(-t / .012), b + .5 * bt, .05)
        if i % 4 == 0:
            t = tt(4 * bt)
            add(o, sum(np.sin(2 * np.pi * hz(n) * t) for n in c) * np.minimum(1, t / .3)
                * np.minimum(1, (t[-1] - t) / .3), b, .06)
        i += 1
    add(o, sum(pluck(n, 1.0) for n in (65, 69, 72, 77)), max(0, dur - .65), .3)
    t = np.arange(len(o)) / SR
    o *= np.minimum(1, (dur - t) / .35) * np.minimum(1, t / .15)
    return o / np.abs(o).max() * .8


def blip(a, b, d=.11):
    t = tt(d)
    f = a * (b / a) ** (t / d)
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t / .035) * np.minimum(1, t / .002)


def cross():
    """Two quick taps, one for each stroke of the red cross."""
    t = tt(.14)
    hit = .8 * np.sin(2 * np.pi * 150 * t * (1 - t)) * np.exp(-t / .04) \
        + .35 * np.random.default_rng(3).standard_normal(len(t)) * np.exp(-t / .012)
    o = np.zeros(int(.3 * SR))
    add(o, hit, 0)
    add(o, hit, .13)
    return o


def coin():
    t = tt(.6)
    o = .7 * np.sin(2 * np.pi * 1976 * t) * np.exp(-t / .05)
    k = int(.075 * SR)
    o[k:] += (np.sin(2 * np.pi * 2637 * t) * np.exp(-t / .16))[:-k]
    return o * np.minimum(1, t / .002)


def whoosh(d=.34):
    n = int(d * SR)
    r = np.random.default_rng(5).standard_normal(n)
    r = np.convolve(r, np.ones(9) / 9, "same") - np.convolve(r, np.ones(80) / 80, "same")
    return r * np.sin(np.pi * np.arange(n) / n) ** 2


FX = {"pop": (lambda: blip(380, 900), .8), "soft_pop": (lambda: blip(320, 560), .4),
      "tick_pop": (lambda: blip(600, 1200), .5), "cross": (cross, .7), "coin": (coin, .55), "whoosh": (whoosh, .8)}


def voice(cfg, plan):
    raw = os.path.join(cfg["workdir"], "full.wav")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", resolve(cfg, cfg["video"]), "-vn", "-af",
                    "highpass=f=80,afftdn=nr=8:nf=-45", "-ac", "1", "-ar", str(SR), "-c:a", "pcm_s16le", raw], check=True)
    with wave.open(raw) as w:
        x = np.frombuffer(w.readframes(w.getnframes()), "<i2").astype(float) / 32768
    o, f = np.zeros(int(plan["duration"] * SR)), int(.02 * SR)
    for s in plan["segments"]:
        c = x[int(s["in"] * SR):int(s["out"] * SR)].copy()
        if len(c) < 2 * f:
            raise SystemExit(f"segment {s['in']}-{s['out']} is outside the video")
        c[:f] *= np.linspace(0, 1, f)
        c[-f:] *= np.linspace(1, 0, f)
        add(o, c, s["at"])
    return o


def mix(cfg, plan):
    w, dur = cfg["workdir"], plan["duration"]
    a = cfg.get("audio", {})
    fx = np.zeros(int(dur * SR))
    for x in plan["sfx"]:
        make, gain = FX[x["sound"]]
        add(fx, make(), x["at"], gain)
    if not plan["sfx"]:
        print("WARNING: no sfx in the config, this is an incomplete edit")
    music = resolve(cfg, a["music_file"]) if a.get("music_file") else save(os.path.join(w, "bed.wav"), bed(dur))
    out = os.path.join(w, "mix.wav")
    graph = (f"[0:a]loudnorm=I={a.get('voice_lufs', -16.5)}:TP=-2:LRA=7,aresample=48000,asplit=2[v][k];"
             f"[1:a]aresample=48000,aformat=channel_layouts=mono,volume={a.get('music_db', -15)}dB[b];"
             "[b][k]sidechaincompress=threshold=0.04:ratio=4:attack=15:release=250[d];"
             f"[2:a]volume={a.get('sfx_db', -13)}dB[f];[v][d][f]amix=inputs=3:duration=first:normalize=0,"
             f"alimiter=limit=0.84:level=0:latency=1,pan=stereo|c0=c0|c1=c0,atrim=duration={dur}[a]")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", save(os.path.join(w, "voice.wav"), voice(cfg, plan)),
                    "-stream_loop", "-1", "-i", music, "-i", save(os.path.join(w, "fx.wav"), fx),
                    "-filter_complex", graph, "-map", "[a]", out], check=True)
    return out
