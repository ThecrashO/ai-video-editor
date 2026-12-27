"""Turn config.json into an output-time plan. Every `at` is a SOURCE second: when that word is spoken in `video`.

Usage:  python pipeline/plan.py config.json
"""
import json
import os
import sys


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
    fps, segs, at = cfg.get("fps", 30), [], 0.0
    for a, b in cfg["segments"]:
        if not 0 <= a < b:
            raise SystemExit(f"bad segment {a}-{b}")
        segs.append({"in": a, "out": b, "at": round(at, 4)})
        at += b - a
    dur = cfg.get("duration") or round(at, 3)
    if dur < at - 0.001:
        raise SystemExit(f"duration {dur}s is shorter than the kept speech ({at:.2f}s)")

    def m(t):
        for s in segs:
            if s["in"] - 1e-6 <= t <= s["out"] + 1e-6:
                return round(s["at"] + t - s["in"], 4)
        raise SystemExit(f"{t}s is not inside a kept segment")

    # captions: a block stays until the next one, or until its own `until`
    caps = []
    for c in cfg["captions"]:
        lines = [[{"t": w["t"], "at": m(w["at"]), "key": bool(w.get("key"))} for w in line] for line in c["lines"]]
        caps.append({"start": lines[0][0]["at"], "end": m(c["until"]) if "until" in c else dur, "lines": lines})
    for a, b in zip(caps, caps[1:]):
        if b["start"] <= a["start"]:
            raise SystemExit("captions must be in spoken order")
        a["end"] = min(a["end"], b["start"])
    if caps:  # the hook word is already on the very first frame
        caps[0]["start"], caps[0]["lines"][0][0]["at"] = 0.0, -0.2

    shots = []
    for x in cfg["shots"]:
        if x.get("hide") and not x.get("still"):
            raise SystemExit("`hide` boxes do not follow a moving camera: set \"still\": true on that shot")
        src = x.get("src", x["at"])
        shots.append({"start": m(x["at"]), "file": x.get("file"), "src": src, "crop": x["crop"], "still": bool(x.get("still")),
                      "hide": x.get("hide", []), "blur_below": x.get("blur_below"), "shade": x.get("shade", 1.0)})
    shots[0]["start"] = 0.0
    for a, b in zip(shots, shots[1:] + [{"start": dur}]):
        a["end"] = b["start"]
        if a["end"] <= a["start"]:
            raise SystemExit("shots must be in spoken order")

    plan = {"fps": fps, "duration": dur, "speech_end": round(at, 3), "segments": segs, "captions": caps, "shots": shots}
    w = [f"shot at {s['start']:.2f}s lasts {s['end'] - s['start']:.1f}s: cut it, or change the crop" for s in shots
         if s["end"] - s["start"] > 3]
    w += [f"{sum(k['key'] for ln in c['lines'] for k in ln)} yellow words in the block at {c['start']:.2f}s: use one" for c in caps
          if sum(k["key"] for ln in c["lines"] for k in ln) > 1]
    if shots[0]["src"] == cfg["shots"][0]["at"] and not shots[0]["file"]:
        w.append("the first shot is the speaker: open on the result instead when there is one")
    plan["warnings"] = w
    with open(os.path.join(cfg["workdir"], "plan.json"), "w", encoding="utf-8") as f:
        json.dump(plan, f, ensure_ascii=False, indent=1)
    return plan


def show(p):
    print(f"{p['duration']:.2f}s, speech ends {p['speech_end']:.2f}s")
    for s in p["shots"]:
        print(f"shot {s['start']:6.2f}-{s['end']:6.2f}  {s['file'] or 'video'} @ {s['src']}{'  still' if s['still'] else ''}")
    for c in p["captions"]:
        print(f"text {c['start']:6.2f}-{c['end']:6.2f}  " + " / ".join(" ".join(f"[{w['t']}]" if w["key"] else w["t"] for w in ln)
                                                                    for ln in c["lines"]))
    for w in p["warnings"]:
        print("WARNING:", w)


if __name__ == "__main__":
    show(build(load(sys.argv[1])))
