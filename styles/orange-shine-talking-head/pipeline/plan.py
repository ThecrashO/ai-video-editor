"""Turn the marked-up transcript + word times into the edit plan the renderer draws.

Anchors use the shared format from edit/plan.py: {"word": ..}, {"line": ..}, {"t": ..}, plus "offset".

Usage:  python -m pipeline.plan config.json      -> work/plan.json   (needs work/words.json)
"""
import json
import subprocess
import sys

from .word_lock import Anchors
from edit.common import load_config, resolve, work
from edit.plan import make_resolver

DEFAULTS = {
    "card_lead": 0.08,      # card appears this long before its first word
    "min_card": 1.4,        # shorter cards without a keyword merge into the next one
    "min_keyword": 0.8,     # every orange keyword stays on screen at least this long
    "max_merged_chars": 48,
}


def probe(cfg):
    out = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries",
                          "stream=r_frame_rate:format=duration", "-of", "json", resolve(cfg, cfg["video"])],
                         capture_output=True, text=True, check=True).stdout
    d = json.loads(out)
    a, b = d["streams"][0]["r_frame_rate"].split("/")
    fps = round(float(a) / float(b))
    return float(d["format"]["duration"]), fps if fps in (24, 25, 30) else 30


def make_cards(toks, dur, o):
    cards = []
    for t in toks:
        if not cards or cards[-1]["id"] != t["card"]:
            cards.append({"id": t["card"], "w": []})
        cards[-1]["w"].append(t)

    # short cards without a keyword join the next card of the same line
    merged, i = [], 0
    while i < len(cards):
        w, line = cards[i]["w"], cards[i]["id"][0]
        while (i + 1 < len(cards) and cards[i + 1]["id"][0] == line and not any(x["key"] for x in w)
               and w[-1]["e"] - w[0]["s"] < o["min_card"]
               and len(" ".join(x["t"] for x in w + cards[i + 1]["w"])) < o["max_merged_chars"]):
            w = w + cards[i + 1]["w"]
            i += 1
        merged.append(w)
        i += 1
    out = []
    for i, w in enumerate(merged):
        end = merged[i + 1][0]["s"] - o["card_lead"] if i + 1 < len(merged) else dur - 0.04
        out.append({"start": max(0.0, w[0]["s"] - o["card_lead"]), "end": end, "w": w})

    # a keyword at the end of a card would vanish at once: pull the next words in as a white tail line
    held, i = [], 0
    while i < len(out):
        c = out[i]
        key = next((x for x in c["w"] if x["key"]), None)
        while (key and i + 1 < len(out) and c["end"] - key["s"] < o["min_keyword"] + 0.1 and key is c["w"][-1]
               and not any(x["key"] for x in out[i + 1]["w"]) and len(out[i + 1]["w"]) <= 4):
            c = {"start": c["start"], "end": out[i + 1]["end"], "w": c["w"] + out[i + 1]["w"]}
            i += 1
        held.append(c)
        i += 1
    # still too short: keep the card a little longer and start the next one a little later
    for a, b in zip(held, held[1:]):
        need = a["w"][-1]["s"] + 0.45
        key = next((x for x in a["w"] if x["key"]), None)
        if key:
            need = max(need, key["s"] + o["min_keyword"])
        new = min(need, b["w"][0]["s"] + 0.35)
        if new > a["end"]:
            a["end"], b["start"] = new, max(b["start"], new)
    return held


def build(cfg):
    with open(work(cfg, "words.json"), encoding="utf-8") as f:
        toks = json.load(f)
    o = {**DEFAULTS, **cfg.get("captions", {})}
    dur, fps = probe(cfg)
    fps = cfg.get("fps") or fps
    starts, ends = make_resolver(Anchors(toks)), make_resolver(Anchors(toks, "e"))

    cards = make_cards(toks, dur, o)
    punches = [{"start": t["s"], "end": max(t["e"] + 0.3, t["s"] + 0.8), "word": t["t"]} for t in toks if t["punch"]]
    burns = [round(starts(b) - 0.1, 3) for b in cfg.get("burns", [])]

    broll = []
    for b in cfg.get("broll", []):
        s = starts(b["from"]) - 0.1
        e = ends(b["to"]) + 0.15 if "to" in b else s + b["duration"]
        broll.append({"scene": b["scene"], "label": b.get("label"), "start": round(s, 3), "end": round(min(e, dur), 3)})
    broll.sort(key=lambda b: b["start"])
    for a, b in zip(broll, broll[1:]):
        if a["end"] > b["start"] - 0.3:   # overlapping or nearly touching: hard join, no flash of the face
            a["end"] = b["start"]

    # the cursor clicks 1 s after the button appears, so the button starts 1 s before the spoken word
    follow = None
    if cfg.get("follow"):
        click = starts(cfg["follow"]["click_at"])
        follow = {"start": round(click - 1.0, 3), "end": round(min(click + cfg["follow"].get("hold", 1.5), dur - 0.05), 3)}

    plan = {"fps": fps, "duration": round(dur, 3), "zoom": cfg.get("zoom", {}), "punches": punches, "burns": burns,
            "broll": broll, "follow": follow,
            "cards": [{"start": round(c["start"], 3), "end": round(c["end"], 3),
                       "words": [{"t": w["t"] + ("" if w["key"] else " "), "s": w["s"], "key": w["key"]} for w in c["w"]]}
                      for c in cards]}
    plan["warnings"] = check(plan, o)
    with open(work(cfg, "plan.json"), "w", encoding="utf-8") as f:
        json.dump(plan, f, ensure_ascii=False, indent=1)
    return plan


def check(p, o):
    """The rules a finished plan should keep."""
    w = []
    for c in p["cards"]:
        for k in c["words"]:
            if k["key"] and c["end"] - k["s"] < o["min_keyword"] - 0.01:
                w.append(f"keyword {k['t']!r} is only on screen {c['end'] - k['s']:.2f}s")
    for z in p["punches"]:
        if any(b["start"] < z["start"] + 0.4 < b["end"] for b in p["broll"]):
            w.append(f"b-roll hides the punch-in on {z['word']!r}")
    if len(p["burns"]) > 4:
        w.append("more than 4 orange burns: keep them for real topic turns")
    if p["follow"] and p["follow"]["end"] - p["follow"]["start"] < 1.4:
        w.append("the Follow button has no time left after the click")
    return w


def show(p):
    for c in p["cards"]:
        print(f"{c['start']:6.2f}-{c['end']:6.2f}  " + "".join(f"[{x['t']}] " if x["key"] else x["t"] for x in c["words"]))
    print("punch-ins:", ", ".join(f"{z['start']:.2f}" for z in p["punches"]) or "none")
    print("burns:    ", ", ".join(f"{b:.2f}" for b in p["burns"]) or "none")
    for b in p["broll"]:
        print(f"b-roll     {b['start']:.2f}-{b['end']:.2f} {b['scene']}")
    if p["follow"]:
        print(f"follow     {p['follow']['start']:.2f}-{p['follow']['end']:.2f}, click {p['follow']['start'] + 1:.2f}")
    for x in p["warnings"]:
        print("WARNING:", x)


if __name__ == "__main__":
    show(build(load_config(sys.argv[1])))
