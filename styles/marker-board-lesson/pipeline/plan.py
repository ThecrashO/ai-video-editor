"""Turn config.json into an output-time plan. Every `at` is a SOURCE second: when that word is spoken in `video`.

Usage:  python pipeline/plan.py config.json
"""
import json
import os
import sys

ICONS = ("megaphone", "crowd", "shield", "crack", "coin", "question", "person", "bulb", "tick", "cross")
NEEDS = {"text": ("t", "x", "y"), "line": ("from", "to"), "arrow": ("from", "to"), "ring": ("x", "y", "r"),
         "box": ("x", "y", "w", "h"), **{i: ("x", "y") for i in ICONS}}
COLORS = ("ink", "blue", "green", "red")
FRAME = {"x": 290, "y": 1190, "w": 504, "h": 602}  # where the speaker's picture sits on the board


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
    dur = cfg.get("duration") or round(at + 1.0, 2)  # a second to read the finished board
    if dur < at - 0.001:
        raise SystemExit(f"duration {dur}s is shorter than the kept speech ({at:.2f}s)")

    def m(t):
        for s in reversed(segs):  # a time on a join belongs to the part that starts there
            if s["in"] - 1e-6 <= t <= s["out"] + 1e-6:
                return round(s["at"] + t - s["in"], 4)
        last = segs[-1]
        if last["out"] < t <= last["out"] + dur - at:  # the quiet tail
            return round(last["at"] + t - last["in"], 4)
        raise SystemExit(f"{t}s is not inside a kept segment")

    board, marks, warn = m(cfg["board_at"]), [], []
    for x in cfg["marks"]:
        d = x.get("draw")
        if d not in NEEDS:
            raise SystemExit(f"unknown mark {d!r}: use {', '.join(NEEDS)}")
        missing = [k for k in NEEDS[d] if k not in x]
        if missing:
            raise SystemExit(f"{d} at {x['at']} needs {', '.join(missing)}")
        if x.get("color", "ink") not in COLORS:
            raise SystemExit(f"color must be one of {', '.join(COLORS)}")
        t = round(m(x["at"]) + x.get("delay", 0), 4)
        if x.get("on") == "video" and t >= board:
            warn.append(f"{d} at {t:.2f}s is on the video, but the board is already open")
        if x.get("on") != "video" and t < board:
            raise SystemExit(f"{d} at {t:.2f}s is drawn before the board opens at {board:.2f}s: set \"on\": \"video\"")
        if t + x.get("for", .4) > dur - .3:
            warn.append(f"{d} at {t:.2f}s finishes too late to read")
        if d == "text" and x.get("size", 98) < 60:
            warn.append(f"{x['t']!r} is too small for a phone")
        marks.append({**x, "at": t})
    busy = sorted((k["at"], k["at"] + k.get("for", .4)) for k in marks if k["draw"] == "text")
    warn += [f"two texts are written at once near {b[0]:.2f}s" for a, b in zip(busy, busy[1:]) if b[0] < a[1] - .02]
    plan = {"fps": cfg.get("fps", 30), "duration": dur, "speech_end": round(at, 3), "segments": segs, "board_at": board,
            "frame": FRAME, "marks": marks, "tap": m(cfg["tap"]) if cfg.get("tap") else None, "warnings": warn}
    with open(os.path.join(cfg["workdir"], "plan.json"), "w", encoding="utf-8") as f:
        json.dump(plan, f, ensure_ascii=False, indent=1)
    return plan


def show(p):
    print(f"{p['duration']:.2f}s, speech ends {p['speech_end']:.2f}s, board opens {p['board_at']:.2f}s")
    for x in p["marks"]:
        print(f"{x['at']:6.2f}  {x['draw']:9} {x.get('color', 'ink'):5} {x.get('t', '')}")
    for w in p["warnings"]:
        print("WARNING:", w)


if __name__ == "__main__":
    show(build(load(sys.argv[1])))
