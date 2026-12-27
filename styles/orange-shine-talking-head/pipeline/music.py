"""Ducked Music Bed: an original synthesised cinematic pad with timed sound effects.

Am-F-C-G at 84 BPM: detuned pad, sub-bass pulse, a soft arpeggio once the hook is over, an airy
noise bed, and a riser + low impact on every orange burn.
"""
import wave

import numpy as np

from edit.common import resolve, work

SR, BPM = 44100, 84
CHORDS = [[57, 60, 64], [53, 57, 60], [48, 55, 64], [55, 59, 62]]
BASS = [45, 41, 48, 43]


def note(m):
    return 440 * 2 ** ((m - 69) / 12)


def synth(dur, hits, hook_end=2.0):
    beat = 60 / BPM
    bar = beat * 4
    t = np.arange(int(SR * dur)) / SR
    out = np.zeros_like(t)
    rng = np.random.default_rng(1)
    for i in range(int(dur / bar) + 1):
        s = i * bar
        idx = np.where((t >= s) & (t < s + bar + 0.6))[0]
        if not len(idx):
            break
        tt = t[idx] - s
        chord = CHORDS[i % 4]
        env = np.minimum(1, tt / 0.9) * np.exp(-np.maximum(0, tt - bar) / 0.3)
        pad = sum(np.sin(2 * np.pi * note(m) * tt * (1 + d)) * 0.5 for m in chord for d in (-0.003, 0, 0.004)) / 9
        out[idx] += pad * env * 0.5
        for b in (0, 2):  # sub-bass on beats 1 and 3
            on = (tt >= b * beat) & (tt < b * beat + beat * 1.6)
            bt = tt[on] - b * beat
            out[idx[on]] += np.sin(2 * np.pi * note(BASS[i % 4] - 12) * bt) * np.exp(-bt / 0.5) * 0.55
        if s > hook_end:  # soft arpeggio for momentum
            for k in range(8):
                p0 = k * beat / 2
                on = (tt >= p0) & (tt < p0 + 0.5)
                pt = tt[on] - p0
                m = chord[k % 3] + 12 + (12 if k % 4 == 3 else 0)
                out[idx[on]] += np.sin(2 * np.pi * note(m) * pt) * np.exp(-pt / 0.12) * 0.12
    out += np.convolve(rng.standard_normal(len(t)), np.ones(200) / 200, "same") * 3 * 0.04
    for hit in hits:
        r = (t > hit - 1.2) & (t < hit)
        rt = t[r] - (hit - 1.2)
        out[r] += rng.standard_normal(r.sum()) * (rt / 1.2) ** 2 * 0.25 * np.sin(np.pi * rt / 1.2 * 0.5)
        h = (t >= hit) & (t < hit + 1.5)
        ht = t[h] - hit
        out[h] += np.sin(2 * np.pi * (55 - 20 * ht) * ht) * np.exp(-ht / 0.35) * 0.9
    out *= np.minimum(1, t / 1.5) * np.minimum(1, (dur - t) / 2.0)
    out /= np.abs(out).max() * 1.05
    return np.stack([out, np.roll(out, int(SR * 0.012))], 1)


def make(cfg, plan):
    """-> path of the music file, or None when music is switched off."""
    m = cfg.get("music", {})
    if m is False or m.get("off"):
        return None
    if m.get("file"):
        return resolve(cfg, m["file"])
    path = work(cfg, "music.wav")
    st = synth(plan["duration"], plan["burns"] or [min(0.65, plan["duration"] / 2)])
    with wave.open(path, "w") as w:
        w.setnchannels(2)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes((st * 32767).astype(np.int16).tobytes())
    return path
