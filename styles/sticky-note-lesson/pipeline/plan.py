"""Turn config.json into an output-time plan. Every time in the config is a SOURCE second (when the word is spoken).

A word is looked up inside the kept `segments`, so the same numbers stay right when a segment is added or moved.
Usage:  python pipeline/plan.py config.json
"""
import json
import os
import sys

SCENES = {"trend": (1, False), "consumer": (1, False), "creator": (1, False), "pattern": (3, True)}  # marks, full screen
KINDS = ("key", "avoid", "line")
SOUNDS = ("pop", "soft_pop", "tick_pop", "cross", "coin", "whoosh")


def load(path):
    with open(path, encoding="utf-8") as f:
        cfg = json.load(f)
    cfg["_base"] = os.path.dirname(os.path.abspath(path))
    cfg["workdir"] = resolve(cfg, cfg.get("workdir", "work"))
    os.makedirs(cfg["workdir"], exist_ok=True)
    return cfg


def resolve(cfg, p):
    return p if p is None or os.path.isabs(p) else os.path.join(cfg["_base"], p)


def build(cfg):
    fps, gap = cfg.get("fps", 30), cfg.get("gap", 0.12)
    segs, at = [], 0.0
    for a, b in cfg["segments"]:
        if not 0 <= a < b:
            raise SystemExit(f"bad segment {a}-{b}")
        segs.append({"in": a, "out": b, "at": round(at, 4)})
        at += b - a + gap
    speech = at - gap
    dur = cfg.get("duration") or round(speech + 0.3, 2)
    if dur < speech - 0.001:
        raise SystemExit(f"duration {dur}s is shorter than the kept speech ({speech:.2f}s)")

    def m(t):
        """Source second -> output second. Up to 0.35 s of lead-in or tail around a segment is allowed."""
        for s in segs:
            if s["in"] <= t <= s["out"]:
                return round(s["at"] + t - s["in"], 4)
        s = min(segs, key=lambda s: min(abs(t - s["in"]), abs(t - s["out"])))
        if min(abs(t - s["in"]), abs(t - s["out"])) > 0.35:
            raise SystemExit(f"{t}s is not inside a kept segment")
        return round(max(0.0, s["at"] + t - s["in"]), 4)

    scenes = []
    for x in cfg["scenes"]:
        if x["art"] not in SCENES:
            raise SystemExit(f"unknown scene {x['art']!r}: use {', '.join(SCENES)} or add it to overlay.html and plan.py")
        n, full = SCENES[x["art"]]
        if len(x["marks"]) != n:
            raise SystemExit(f"scene {x['art']} needs {n} mark(s)")
        scenes.append({"art": x["art"], "start": m(x["at"]), "marks": [m(t) for t in x["marks"]], "full": full})
    scenes[0]["start"] = 0.0
    for a, b in zip(scenes, scenes[1:] + [{"start": dur + 1}]):
        if b["start"] <= a["start"]:
            raise SystemExit("scenes must be in spoken order")
        a["end"] = b["start"]

    # a caption stays until the next one on the same line, or until its scene ends
    caps = []
    for c in cfg["captions"]:
        if c.get("kind", "line") not in KINDS:
            raise SystemExit(f"caption kind must be one of {KINDS}")
        s = m(c["at"])
        sc = [x for x in scenes if x["start"] <= s + 0.001][-1]
        kind = c.get("kind", "line")
        y = c.get("y") or ((140 if kind == "avoid" else 930) if sc["full"] else (1192 if kind == "line" else 1062))
        caps.append({"text": c["text"], "kind": kind, "start": s, "end": sc["end"], "y": y})
    for i, a in enumerate(caps):
        later = [b["start"] for b in caps[i + 1:] if b["y"] == a["y"] and b["start"] > a["start"]]
        a["end"] = min([a["end"]] + later)

    sfx = []
    for x in cfg.get("sfx", []):
        if x["sound"] not in SOUNDS:
            raise SystemExit(f"unknown sound {x['sound']!r}: use {', '.join(SOUNDS)}")
        sfx.append({"sound": x["sound"], "at": m(x["at"])})
    plan = {"fps": fps, "duration": dur, "speech_end": round(speech, 3), "segments": segs, "scenes": scenes,
            "captions": caps, "sfx": sfx}
    plan["warnings"] = [f"caption {c['text']!r} is only on screen {c['end'] - c['start']:.2f}s" for c in caps
                        if min(c["end"], dur) - c["start"] < 0.7]
    with open(os.path.join(cfg["workdir"], "plan.json"), "w", encoding="utf-8") as f:
        json.dump(plan, f, ensure_ascii=False, indent=1)
    return plan


def show(p):
    print(f"{p['duration']:.2f}s, speech ends {p['speech_end']:.2f}s")
    for x in p["scenes"]:
        print(f"scene {x['start']:6.2f}  {x['art']}  marks {x['marks']}{'  full screen' if x['full'] else ''}")
    for c in p["captions"]:
        print(f"note  {c['start']:6.2f}-{min(c['end'], p['duration']):6.2f}  {c['kind']:5} {c['text']}")
    for x in p["sfx"]:
        print(f"sfx   {x['at']:6.2f}  {x['sound']}")
    for w in p["warnings"]:
        print("WARNING:", w)


if __name__ == "__main__":
    show(build(load(sys.argv[1])))
