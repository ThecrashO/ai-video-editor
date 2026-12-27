"""Cyan Glow sound: an original sparse instrumental under the voice and one soft digital tick.

The tick lands on the first cyan keyword. Both sounds are synthesised here, so no licensed
audio is involved. Config (all optional):
  "music": {"file": null, "level_db": -19}   own instrumental instead of the synth; false = none
  "sfx":   {"file": null, "level_db": -14}   own effect instead of the synth tick; false = none
Your own music file is looped to the length of the video.
"""
import os
import subprocess
import sys
import wave

import numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # style folder: makes `edit` importable
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)

from edit.common import resolve, work  # noqa: E402

SR, BPM = 48000, 96
CHORDS = [[50, 57, 65], [46, 53, 62], [41, 53, 60], [48, 55, 64]]   # Dm Bb F C


def hz(m):
    return 440 * 2 ** ((m - 69) / 12)


def bed(dur):
    """Soft pad with a sparse glassy pluck; no drums, so consonants stay clear."""
    n = max(1, int(SR * dur))
    t = np.arange(n) / SR
    out = np.zeros(n)
    beat = 60 / BPM
    bar = beat * 4
    for i in range(int(dur / bar) + 1):
        a, b = int(i * bar * SR), min(n, int((i * bar + bar + 0.8) * SR))
        if a >= n:
            break
        tt = t[a:b] - i * bar
        chord = CHORDS[i % 4]
        env = np.minimum(1, tt / 0.7) * np.exp(-np.maximum(0, tt - bar) / 0.25)
        out[a:b] += env * sum(np.sin(2 * np.pi * hz(m) * tt * d) for m in chord for d in (0.998, 1.002)) / 12
        for k, step in enumerate((0, 1.5, 3)):
            on = tt >= step * beat
            pt = tt[on] - step * beat
            f = hz(chord[k] + 24)
            out[a:b][on] += 0.16 * np.exp(-pt / 0.22) * np.minimum(1, pt / 0.004) * \
                (np.sin(2 * np.pi * f * pt) + 0.3 * np.sin(4 * np.pi * f * pt))
    fade = min(1.0, dur / 4)
    out *= np.clip(t / fade, 0, 1) * np.clip((dur - t) / fade, 0, 1)
    return out / max(np.abs(out).max(), 1e-9) * 0.9


def tick():
    t = np.arange(int(SR * 0.09)) / SR
    x = (np.sin(2 * np.pi * 2400 * t) + 0.5 * np.sin(2 * np.pi * 3600 * t)) * np.exp(-t / 0.016)
    x *= np.minimum(1, t / 0.001)
    return x / np.abs(x).max() * 0.9


def save(path, x):
    with wave.open(path, "w") as w:
        w.setparams((1, 2, SR, 0, "NONE", ""))
        w.writeframes((x * 32767).astype("<i2").tobytes())
    return path


def layer(cfg, key):
    """-> settings dict, or None when the layer is switched off."""
    v = cfg.get(key, {})
    return None if v is False or (v or {}).get("off") else (v or {})


def tick_time(tl):
    """The first cyan keyword, else the ending name, else the first caption."""
    times = [c["t0"] for c in tl["captions"] if c.get("main")]
    if not times and tl.get("cta"):
        times = [tl["cta"]["t0"]]
    times = times or [c["t0"] for c in tl["captions"]] or [0.15]
    return min(max(0.0, times[0]), max(0.0, tl["outdur"] - 0.1))


def mix(cfg, tl, cut):
    """Mix the layers under the voice of `cut`. -> path of the file holding the final audio."""
    music, sfx = layer(cfg, "music"), layer(cfg, "sfx")
    if music is None and sfx is None:
        print("WARNING: music and sfx are off, this is a voice-only intermediate")
        return cut
    dur = tl["outdur"]
    fmt = "aresample=48000,aformat=sample_fmts=fltp:channel_layouts=stereo"
    ins, layers = ["-i", cut], ["[voice]"]
    graph = [f"[0:a]{fmt},apad,atrim=duration={dur}" + (",asplit=2[voice][key]" if music is not None else "[voice]")]
    if music is not None:
        path = resolve(cfg, music["file"]) if music.get("file") else save(work(cfg, "bed.wav"), bed(dur))
        ins += ["-stream_loop", "-1", "-i", path]
        fade = min(0.5, dur / 4)
        graph.append(f"[1:a]{fmt},atrim=duration={dur},afade=t=in:d={fade},afade=t=out:st={dur - fade}:d={fade},"
                     f"volume={music.get('level_db', -19)}dB[bed]")
        graph.append("[bed][key]sidechaincompress=threshold=0.035:ratio=5:attack=15:release=280[ducked]")
        layers.append("[ducked]")
    if sfx is not None:
        at = tick_time(tl)
        path = resolve(cfg, sfx["file"]) if sfx.get("file") else save(work(cfg, "tick.wav"), tick())
        ins += ["-i", path]
        graph.append(f"[{2 if music is not None else 1}:a]{fmt},volume={sfx.get('level_db', -14)}dB,"
                     f"adelay={round(at * 1000)}:all=1[fx]")
        layers.append("[fx]")
        print(f"sfx at {at:.2f}s")
    graph.append("".join(layers) + f"amix=inputs={len(layers)}:duration=first:normalize=0,"
                 f"alimiter=limit=0.8:level=0:latency=1,atrim=duration={dur}[a]")
    out = work(cfg, "mix.m4a")
    subprocess.run(["ffmpeg", "-v", "error", "-y", *ins, "-filter_complex", ";".join(graph), "-map", "[a]",
                    "-c:a", "aac", "-b:a", "320k", out], check=True)
    return out
