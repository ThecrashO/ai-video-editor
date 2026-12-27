"""Voice, an original soft piano bed and a felt-tip sound that follows every stroke, mixed to work/mix.wav."""
import json
import os
import subprocess
import wave

import numpy as np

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


def key(n, d=1.6):
    t, f = T(d), hz(n)
    return sum(a * np.sin(2 * np.pi * f * k * t * (1 + .0004 * k * k)) * np.exp(-t * (1.6 + k * 1.3))
               for k, a in ((1, 1), (2, .35), (3, .14), (4, .05))) * np.minimum(1, t / .006) * np.minimum(1, (d - t) / .05)


def bed(dur, r):
    """Soft felt piano, C Am F G at 88 BPM. It opens up after 4 s and ends on a held chord."""
    m, q, b = np.zeros(int(dur * SR)), 60 / 88, 0
    prog = [(48, [64, 67, 71]), (45, [64, 67, 72]), (41, [60, 64, 69]), (43, [62, 67, 71])]
    while b * 4 * q <= dur - 1:
        s, (root, c) = b * 4 * q, prog[b % 4]
        add(m, key(root, 2.6), s, .6)
        for k, n in enumerate((0, 1, 2, 1, 0, 2, 1, 2)):
            at = s + k * q / 2
            if at < dur - .9:
                add(m, key(c[n] + (12 if at > 4.1 and k % 4 == 2 else 0), 1.3), at + r.uniform(0, .008), .34 if k % 2 else .42)
        if s > 4:
            t = T(4 * q)
            add(m, sum(np.sin(2 * np.pi * hz(n) * t) for n in c) * np.clip(np.sin(np.pi * t / (4 * q)), 0, 1) ** .7, s, .05)
        b += 1
    add(m, sum(key(n, 1.4) for n in (48, 60, 64, 67)), dur - .8, .3)
    m *= np.minimum(1, (dur - np.arange(len(m)) / SR) / .5)
    return m / np.abs(m).max() * .8


def marker(d, text, r):
    n = int(d * SR)
    w = r.standard_normal(n + 400)
    w = (np.convolve(w, np.ones(5) / 5, "same") - np.convolve(w, np.ones(22) / 22, "same"))[200:200 + n]
    u = np.arange(n) / SR
    return w * (.35 + .65 * np.abs(np.sin(np.pi * u * (7 if text else 3.2) + r.uniform(0, 3)))) \
        * np.minimum(1, u / .01) * np.minimum(1, (d - u) / .02)


def effects(plan, strokes, r):
    fx = np.zeros(int(plan["duration"] * SR))
    for s in strokes:
        if s["d"] >= .1 and s["at"] < plan["duration"]:
            add(fx, marker(s["d"], s["text"], r), s["at"], .55 if s["text"] else .7)
    fx = fx / max(np.abs(fx).max(), 1e-9) * .6
    if plan["tap"] is not None:
        t = T(.12)
        add(fx, np.sin(2 * np.pi * 190 * t) * np.exp(-t / .03) + .4 * np.sin(2 * np.pi * 820 * t) * np.exp(-t / .008), plan["tap"], .95)
    return np.clip(fx, -1, 1)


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
    w, dur, a, r = cfg["workdir"], plan["duration"], cfg.get("audio", {}), np.random.default_rng(4)
    with open(os.path.join(w, "overlay", "strokes.json"), encoding="utf-8") as f:
        strokes = json.load(f)
    own = bed(dur, r)
    music = resolve(cfg, a["music_file"]) if a.get("music_file") else save(os.path.join(w, "bed.wav"), own)
    out = os.path.join(w, "mix.wav")
    graph = (f"[0:a]loudnorm=I={a.get('voice_lufs', -15.8)}:TP=-2:LRA=7,aresample=48000,asplit=2[v][k];"
             f"[1:a]aresample=48000,aformat=channel_layouts=mono,volume={a.get('music_db', -14)}dB[b];"
             "[b][k]sidechaincompress=threshold=0.04:ratio=4:attack=15:release=260[d];"
             f"[2:a]volume={a.get('marker_db', -12)}dB[f];[v][d][f]amix=inputs=3:duration=first:normalize=0,"
             f"alimiter=limit=0.84:level=0:latency=1,pan=stereo|c0=c0|c1=c0,atrim=duration={dur}[a]")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", save(os.path.join(w, "voice.wav"), voice(cfg, plan)),
                    "-stream_loop", "-1", "-i", music, "-i", save(os.path.join(w, "fx.wav"), effects(plan, strokes, r)),
                    "-filter_complex", graph, "-map", "[a]", out], check=True)
    return out
