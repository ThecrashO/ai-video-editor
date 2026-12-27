"""Turn config.json into an output-time plan. Every time is a SOURCE second: when that word is spoken in `video`.

Usage:  python pipeline/plan.py config.json
"""
import json
import os
import sys

HAIR, MOODS = ("short", "long"), ("smile", "big", "flat")
TOP, SAME, SWITCH, MOST = 140, 170, 185, 3  # first bubble, step to the next bubble, most bubbles in one chat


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
    dur = cfg.get("duration") or round(at + .15, 2)
    if dur < at - 0.001:
        raise SystemExit(f"duration {dur}s is shorter than the kept speech ({at:.2f}s)")

    def m(t):
        for s in reversed(segs):
            if s["in"] - 1e-6 <= t <= s["out"] + 1e-6:
                return round(s["at"] + t - s["in"], 4)
        raise SystemExit(f"{t}s is not inside a kept segment")

    chats, warn = [], []
    for c in cfg["chats"]:
        av = {"hair": "short", "mood": "smile", "top": "#2BB3A3", "bg": "#BFE6E8", **c.get("avatar", {})}
        if av["hair"] not in HAIR or av["mood"] not in MOODS:
            raise SystemExit(f"avatar hair: {', '.join(HAIR)}; mood: {', '.join(MOODS)}")
        if len(c["messages"]) > MOST:
            raise SystemExit(f"{c['name']}: at most {MOST} messages fit in one chat, start another chat")
        msgs, y = [], TOP
        for i, x in enumerate(c["messages"]):
            if x.get("from") not in ("them", "me"):
                raise SystemExit("a message needs \"from\": \"them\" or \"me\"")
            if i:
                y += SAME if x["from"] == c["messages"][i - 1]["from"] else SWITCH
            t = m(x["at"])
            typing = m(x["typing"]) if "typing" in x else round(max(0, t - .4), 4)
            if typing > t:
                raise SystemExit(f"{x['text']!r} is typed after it is sent")
            msgs.append({"from": x["from"], "text": x["text"], "typing": typing, "at": t, "y": y,
                         "heart": m(x["heart"]) if "heart" in x else None, "seen": m(x["seen"]) if "seen" in x else None})
        for a, b in zip(msgs, msgs[1:]):
            if b["at"] <= a["at"]:
                raise SystemExit("messages must be in spoken order")
        chats.append({"name": c["name"], "avatar": av, "start": m(c["at"]), "messages": msgs})
    for a, b in zip(chats, chats[1:] + [{"start": dur}]):
        last = a["messages"][-1]
        if b["start"] < last["at"]:
            raise SystemExit(f"{a['name']}: the chat leaves before its last message")
        if b["start"] - last["at"] < .8:
            warn.append(f"{last['text']!r} is only on screen {b['start'] - last['at']:.2f}s")
    plan = {"fps": cfg.get("fps", 30), "duration": dur, "speech_end": round(at, 3), "segments": segs, "chats": chats, "warnings": warn}
    with open(os.path.join(cfg["workdir"], "plan.json"), "w", encoding="utf-8") as f:
        json.dump(plan, f, ensure_ascii=False, indent=1)
    return plan


def show(p):
    print(f"{p['duration']:.2f}s, speech ends {p['speech_end']:.2f}s")
    for c in p["chats"]:
        print(f"chat {c['start']:6.2f}  {c['name']}")
        for x in c["messages"]:
            print(f"     {x['typing']:6.2f} -> {x['at']:5.2f}  {x['from']:4}  {x['text']}")
    for w in p["warnings"]:
        print("WARNING:", w)


if __name__ == "__main__":
    show(build(load(sys.argv[1])))
