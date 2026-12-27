"""Turn config.json into an output-time plan. Every `at` is a SOURCE second: when that word is spoken in `video`.

Usage:  python pipeline/plan.py config.json
"""
import json
import os
import sys

SCENES = ("trend", "consumer", "creator")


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
    segs, at = [], 0.0
    for a, b in cfg["segments"]:
        if not 0 <= a < b:
            raise SystemExit(f"bad segment {a}-{b}")
        segs.append({"in": a, "out": b, "at": round(at, 4)})
        at += b - a
    dur = cfg.get("duration") or round(at + .35, 2)
    if dur < at - 0.001:
        raise SystemExit(f"duration {dur}s is shorter than the kept speech ({at:.2f}s)")

    def m(t):
        for s in reversed(segs):  # a time on a join belongs to the part that starts there
            if s["in"] - 1e-6 <= t <= s["out"] + 1e-6:
                return round(s["at"] + t - s["in"], 4)
        raise SystemExit(f"{t}s is not inside a kept segment")

    if "turn" not in cfg:
        raise SystemExit("this style needs a `turn`: the source second where the story changes from night to dawn")
    turn, shots, warn = m(cfg["turn"]), [], []
    for x in cfg["shots"]:
        s = m(x["at"])
        dawn = s >= turn - 1e-6
        scene = x.get("scene")
        if scene is not None and scene not in SCENES:
            raise SystemExit(f"unknown scene {scene!r}: use {', '.join(SCENES)}, or draw it in scenes.js and add it to plan.py")
        if scene is None and "crop" not in x:
            raise SystemExit(f"the speaker shot at {x['at']} needs a crop [x, y, width]")
        tone = x.get("tone", "gold" if dawn else "blue")
        if tone not in ("gold", "blue"):
            raise SystemExit("tone is gold or blue")
        text = [{"t": w["t"], "at": m(w["at"]), "key": bool(w.get("key"))} for w in x.get("text", [])]
        shots.append({"start": s, "scene": scene, "src": x["at"], "crop": x.get("crop"), "push": x.get("push", .045),
                      "mood": x.get("mood", 1.0 if dawn else 0.0), "dawn": dawn, "tone": tone, "text": text})
    shots[0]["start"] = 0.0
    for a, b in zip(shots, shots[1:] + [{"start": dur}]):
        a["end"] = b["start"]
        if a["end"] <= a["start"]:
            raise SystemExit("shots must be in spoken order")
        if a["end"] - a["start"] > 4:
            warn.append(f"shot at {a['start']:.2f}s lasts {a['end'] - a['start']:.1f}s: cut it")
        for w in a["text"]:
            if not a["start"] - .02 <= w["at"] < a["end"]:
                raise SystemExit(f"{w['t']!r} is spoken outside its shot")
            if a["end"] - w["at"] < .55:
                warn.append(f"{w['t']!r} is only on screen {a['end'] - w['at']:.2f}s")
    if not any(abs(s["start"] - turn) < .05 for s in shots):
        raise SystemExit("a shot must start on the turn")
    if not 1.5 <= turn <= dur - 1.5:
        warn.append("leave at least 1.5 s on both sides of the turn")
    if all(s["scene"] for s in shots) or not any(s["scene"] for s in shots):
        warn.append("mix speaker shots and drawn scenes")
    plan = {"fps": cfg.get("fps", 30), "duration": dur, "speech_end": round(at, 3), "segments": segs, "turn": turn,
            "shots": shots, "warnings": warn}
    with open(os.path.join(cfg["workdir"], "plan.json"), "w", encoding="utf-8") as f:
        json.dump(plan, f, ensure_ascii=False, indent=1)
    return plan


def show(p):
    print(f"{p['duration']:.2f}s, speech ends {p['speech_end']:.2f}s, turn at {p['turn']:.2f}s")
    for s in p["shots"]:
        print(f"{s['start']:6.2f}-{s['end']:5.2f}  {s['scene'] or 'speaker':9} {s['tone']:4}  " + " / ".join(w["t"] for w in s["text"]))
    for w in p["warnings"]:
        print("WARNING:", w)


if __name__ == "__main__":
    show(build(load(sys.argv[1])))
