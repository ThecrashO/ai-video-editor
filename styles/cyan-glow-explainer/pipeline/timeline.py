"""Build the frame-accurate edit plan (work/timeline.json) on the cut timeline.

Every time in the config is a speech anchor, resolved by the shared edit.plan
resolver on top of Word Lock Sync:
  {"word": "Region"}                    when "Region" is spoken
  {"word": "Region", "after_line": 5}   first time at or after line 5
  {"line": 7}                           start of transcript line 7
  {"t": 12.5}                           fixed source second
plus an optional "offset" in seconds.

Usage:  python pipeline/timeline.py config.json
"""
import json
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # style folder: makes `edit` importable
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)

from edit.common import load_config, work  # noqa: E402
from edit.plan import make_resolver  # noqa: E402

from jumpcut import find_keeps, remap  # noqa: E402
from words import SpokenWords  # noqa: E402

DEFAULT_STYLE = {
    "fill_top": "#8FEAFF", "fill_bottom": "#22D3FF", "glow": "#00C8FF", "glow2": "#00B4FF",
    "pill": "#1EC8E8", "caption_y": 2700, "typewriter": 0.42, "cta_type": 0.9,
}


def build(cfg):
    out = cfg.get("output", {})
    fps = out.get("fps", 60)
    at = make_resolver(SpokenWords(cfg))
    keeps = find_keeps(cfg, fps)
    m = remap(keeps)
    outdur = sum(b - a for a, b in keeps)
    snap = lambda x: round(x * fps) / fps  # noqa: E731

    # Cyan Glow Keywords: each caption from its anchor to the next one (or `until`), held at most `hold` s
    hold = cfg.get("caption_hold", 2.5)
    caps_cfg = cfg.get("captions", [])
    starts = [at(c["at"]) for c in caps_cfg]
    cta_src = at(cfg["cta"]["at"]) if cfg.get("cta") else None
    captions = []
    for i, c in enumerate(caps_cfg):
        s = starts[i]
        if "until" in c:
            e = at(c["until"])
        else:
            nxt = starts[i + 1] if i + 1 < len(starts) else (cta_src if cta_src is not None else 1e9)
            e = min(nxt - 0.05, s + hold)
        t0, t1 = snap(m(s)), snap(m(e))
        if t1 - t0 < 0.3:
            t1 = t0 + 0.3
        pd = snap(m(at(c["pill_at"]))) - t0 if c.get("pill_at") else None
        captions.append(dict(t0=t0, t1=t1, lead=c.get("lead"), main=c.get("main"), pill=c.get("pill"), pd=pd))

    cta = None
    if cfg.get("cta"):
        cta = dict(t0=snap(m(cta_src)), text=cfg["cta"]["text"], pill=cfg["cta"].get("pill"))

    # Blue 3D Motion B-roll scenes, every mark anchored to a spoken word
    broll = []
    for b in cfg.get("broll", []):
        s = at(b["at"])
        e = at(b["until"]) if "until" in b else None
        t0 = snap(m(s))
        t1 = snap(m(e)) if e is not None else snap(t0 + b.get("duration", 3.0))
        broll.append(dict(scene=b["scene"], t0=t0, t1=t1, data=b.get("data", {}),
                          marks=[round(m(at(x)) - t0, 3) for x in b.get("marks", [])]))

    # Snap Jump Cut, part 2: alternate the framing on every cut and every new keyword / scene
    z = cfg.get("zoom", {})
    pattern, min_gap = z.get("pattern", [1.0, 1.15]), z.get("min_gap", 0.9)
    pts = {snap(m(a)) for a, _ in keeps} | {c["t0"] for c in captions} | {b["t0"] for b in broll}
    pts = sorted(p for p in pts if p < outdur - 0.3)
    cuts = []
    for p in pts:
        if not cuts or p - cuts[-1] >= min_gap:
            cuts.append(p)
    zooms = [(c, cuts[i + 1] if i + 1 < len(cuts) else outdur, pattern[i % len(pattern)])
             for i, c in enumerate(cuts)]

    # Zoom-Blur Switch: one radial zoom-blur at the topic change
    tr = cfg.get("transition")
    trans = snap(m(at(tr["at"]))) if tr else None

    style = {**DEFAULT_STYLE, **cfg.get("style", {})}
    tl = dict(fps=fps, outdur=outdur, keeps=keeps, captions=captions, cta=cta, broll=broll,
              zooms=zooms, zoom_anchor=z.get("anchor", [0.5, 0.4]), trans=trans,
              trans_len=tr.get("length", 0.25) if tr else 0.25, style=style)
    with open(work(cfg, "timeline.json"), "w", encoding="utf-8") as f:
        json.dump(tl, f, ensure_ascii=False, indent=1)
    return tl


if __name__ == "__main__":
    tl = build(load_config(sys.argv[1]))
    print(f"output {tl['outdur']:.2f}s, {len(tl['keeps'])} pieces, {len(tl['zooms'])} framing changes")
    for c in tl["captions"]:
        print(f"cap   {c['t0']:6.2f}-{c['t1']:6.2f}  {c['lead'] or ''} | {c['main'] or ''} | {c['pill'] or ''}")
    for b in tl["broll"]:
        print(f"broll {b['t0']:6.2f}-{b['t1']:6.2f}  {b['scene']} marks {b['marks']}")
    if tl["trans"] is not None:
        print(f"zoom-blur at {tl['trans']:.2f}")
    if tl["cta"]:
        print(f"ending at {tl['cta']['t0']:.2f}")
