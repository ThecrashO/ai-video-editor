"""Voice, an original lo-fi bed and original message sounds, mixed to work/mix.wav.

The sounds are synthesised here. Do not replace them with the sounds of a real messaging app.
"""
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


def keys(n, d):  # soft electric piano
    t, f = T(d), hz(n)
    return np.sin(2 * np.pi * f * t + .8 * np.sin(4 * np.pi * f * t) * np.exp(-t * 4)) * np.exp(-t * 1.5) \
        * np.minimum(1, t / .008) * np.minimum(1, (d - t) / .06) * (1 + .12 * np.sin(2 * np.pi * 4.5 * t))


def bed(dur, r):
    """Lo-fi: Fmaj9 Em7 Dm7 G7 at 84 BPM with a swung hat."""
    m, bt, b = np.zeros(int(dur * SR)), 60 / 84, 0
    prog = [(41, [60, 64, 67, 72]), (40, [59, 62, 67, 71]), (38, [57, 60, 65, 69]), (43, [59, 62, 65, 69])]
    while b * 4 * bt <= dur - .6:
        s, (root, c) = b * 4 * bt, prog[b % 4]
        for k, g in ((0, .2), (2.5, .13)):
            for n in c:
                add(m, keys(n, 1.1 if k else 2.2), s + k * bt + r.uniform(0, .012), g)
        for k, d in ((0, .8), (1.75, .35), (2.5, .7)):
            t = T(d)
            add(m, np.sin(2 * np.pi * hz(root) * t) * np.minimum(1, t / .01) * np.minimum(1, (d - t) / .08), s + k * bt, .38)
        for k in (0, 2.5):
            t = T(.2)
            add(m, np.sin(2 * np.pi * (46 * t + 5 * (1 - np.exp(-t / .03)))) * np.exp(-t / .08), s + k * bt, .6)
        for k in (1, 3):
            t = T(.13)
            add(m, np.convolve(r.standard_normal(len(t)), np.ones(4) / 4, "same") * np.exp(-t / .03), s + k * bt, .16)
        for k in range(8):
            t = T(.03)
            n = r.standard_normal(len(t))
            add(m, (n - np.convolve(n, np.ones(6) / 6, "same")) * np.exp(-t / .007), s + (k / 2 + (.08 if k % 2 else 0)) * bt, .05)
        b += 1
    m *= np.minimum(1, (dur - np.arange(len(m)) / SR) / .35)
    return m / np.abs(m).max() * .8


def tone(f0, f1, d, tau):
    t = T(d)
    p = 2 * np.pi * np.cumsum(f0 + (f1 - f0) * np.minimum(1, t / (d * .5))) / SR
    return (np.sin(p) + .25 * np.sin(2 * p)) * np.exp(-t / tau) * np.minimum(1, t / .003)


def received():
    o, a, b, k = np.zeros(int(.3 * SR)), tone(784, 784, .16, .05), tone(1175, 1175, .22, .07), int(.075 * SR)
    o[:len(a)] += .7 * a
    o[k:k + len(b)] += b[:len(o) - k]
    return o


def swipe(r):
    n = int(.3 * SR)
    w = r.standard_normal(n)
    w = np.convolve(w, np.ones(8) / 8, "same") - np.convolve(w, np.ones(80) / 80, "same")
    return w / np.abs(w).max() * np.sin(np.pi * np.arange(n) / n) ** 2


def effects(plan, r):
    fx = np.zeros(int(plan["duration"] * SR))
    for i, c in enumerate(plan["chats"]):
        if i:
            add(fx, swipe(r), max(0, c["start"] - .02), .55)
        for x in c["messages"]:
            add(fx, *((received(), x["at"], .55) if x["from"] == "them" else (tone(420, 900, .17, .06), x["at"], .6)))
            if x["heart"] is not None:
                add(fx, tone(1400, 1700, .08, .025), x["heart"], .3)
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
    w, dur, a, r = cfg["workdir"], plan["duration"], cfg.get("audio", {}), np.random.default_rng(6)
    own = bed(dur, r)
    music = resolve(cfg, a["music_file"]) if a.get("music_file") else save(os.path.join(w, "bed.wav"), own)
    out = os.path.join(w, "mix.wav")
    graph = (f"[0:a]loudnorm=I={a.get('voice_lufs', -17.2)}:TP=-2:LRA=7,aresample=48000,asplit=2[v][k];"
             f"[1:a]aresample=48000,aformat=channel_layouts=mono,volume={a.get('music_db', -15)}dB[b];"
             "[b][k]sidechaincompress=threshold=0.04:ratio=4:attack=12:release=220[d];"
             f"[2:a]volume={a.get('message_db', -10)}dB[f];[v][d][f]amix=inputs=3:duration=first:normalize=0,"
             f"alimiter=limit=0.84:level=0:latency=1,pan=stereo|c0=c0|c1=c0,atrim=duration={dur}[a]")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", save(os.path.join(w, "voice.wav"), voice(cfg, plan)),
                    "-stream_loop", "-1", "-i", music, "-i", save(os.path.join(w, "fx.wav"), effects(plan, r)),
                    "-filter_complex", graph, "-map", "[a]", out], check=True)
    return out
