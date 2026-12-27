"""Voice, an original syncopated beat and one opening whoosh, mixed to work/mix.wav. Only the voice is recorded."""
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


def bed(dur, stop):
    """Kick, snap, bass and off-beat stabs in A minor at 116 BPM. Starts at once and stops dead at `stop`."""
    r, m, q = np.random.default_rng(2), np.zeros(int(dur * SR)), 60 / 116
    t = T(.22)
    kick = np.sin(2 * np.pi * (48 * t + 7 * (1 - np.exp(-t / .03)))) * np.exp(-t / .09)

    def snap():
        n = r.standard_normal(len(T(.12)))
        return (n - np.convolve(n, np.ones(12) / 12, "same")) * np.exp(-T(.12) / .025) * .35

    def bass(n, d):
        t = T(d)
        return np.tanh(1.6 * (np.sin(2 * np.pi * hz(n) * t) + .3 * np.sin(4 * np.pi * hz(n) * t))) \
            * np.minimum(1, t / .005) * np.minimum(1, (d - t) / .03) * .5

    def stab(notes):
        t = T(.16)
        return sum(np.sin(2 * np.pi * hz(n) * t) + .4 * np.sin(4 * np.pi * hz(n) * t) for n in notes) \
            * np.exp(-t / .06) * np.minimum(1, t / .003) * .16

    b = 0
    while b * 4 * q < stop - .3:
        s, root = b * 4 * q, (45, 45, 41, 43)[b % 4]
        for k in (0, 1.5, 2.5):
            add(m, kick, s + k * q, .9)
        for k in (1, 3):
            add(m, snap(), s + k * q, .8)
        for k in range(8):
            t = T(.03)
            add(m, r.standard_normal(len(t)) * np.exp(-t / .008), s + k * q / 2, .05 if b or k > 1 else 0)
        for k, d in ((0, .3), (.75, .18), (1.5, .3), (2.5, .3), (3.5, .2)):
            add(m, bass(root, d), s + k * q, .7)
        for k in (.5, 1.75, 3.25):
            add(m, stab([root + 24, root + (27 if root == 45 else 28), root + 31]), s + k * q, .8)
        b += 1
    e = min(len(m), int(stop * SR))
    m[e:] = 0
    m[e - 480:e] *= np.linspace(1, 0, 480)
    return m / np.abs(m).max() * .85


def whoosh():
    n = int(.42 * SR)
    w = np.random.default_rng(7).standard_normal(n)
    w = np.convolve(w, np.ones(6) / 6, "same") - np.convolve(w, np.ones(70) / 70, "same")
    u = np.arange(n) / n
    w *= np.where(u < .3, (u / .3) ** 2, np.exp(-(u - .3) / .2))
    return w / np.abs(w).max() * .8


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
    w, dur, a = cfg["workdir"], plan["duration"], cfg.get("audio", {})
    fx = np.zeros(int(dur * SR))
    add(fx, whoosh(), 0)
    music = resolve(cfg, a["music_file"]) if a.get("music_file") else \
        save(os.path.join(w, "bed.wav"), bed(dur, max(1.0, plan["speech_end"] - .2)))
    out = os.path.join(w, "mix.wav")
    graph = (f"[0:a]loudnorm=I={a.get('voice_lufs', -15.5)}:TP=-2:LRA=7,aresample=48000,asplit=2[v][k];"
             f"[1:a]aresample=48000,aformat=channel_layouts=mono,volume={a.get('music_db', -13)}dB[b];"
             "[b][k]sidechaincompress=threshold=0.04:ratio=4:attack=8:release=140[d];"
             f"[2:a]volume={a.get('sfx_db', -9)}dB[f];[v][d][f]amix=inputs=3:duration=first:normalize=0,"
             f"alimiter=limit=0.84:level=0:latency=1,pan=stereo|c0=c0|c1=c0,atrim=duration={dur}[a]")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", save(os.path.join(w, "voice.wav"), voice(cfg, plan)),
                    "-stream_loop", "-1", "-i", music, "-i", save(os.path.join(w, "fx.wav"), fx),
                    "-filter_complex", graph, "-map", "[a]", out], check=True)
    return out
