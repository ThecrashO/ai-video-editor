"""Turn the config + speech timing into a frame-accurate edit plan.

Every time in the config can be given as:
  {"line": 11}               start of transcript line 11 (1-based)
  {"word": "Ruby"}            moment that word is spoken (first match)
  {"word": "Ruby", "after_line": 10}   first match in line 10 or later
  {"t": 12.5}                 a fixed time in seconds
plus an optional "offset" in seconds.

Usage:  python -m edit.plan config.json      -> work/plan.json
"""
import json
import sys

from .align import Words
from .common import load_config, work


def make_resolver(words):
    def at(spec, default=None):
        if spec is None:
            return default
        if isinstance(spec, (int, float)):
            return float(spec)
        off = spec.get("offset", 0.0)
        if "t" in spec:
            return spec["t"] + off
        if "line" in spec:
            return words.line_start(spec["line"]) + off
        if "word" in spec:
            t0 = words.line_start(spec["after_line"]) if "after_line" in spec else 0.0
            return words.onset(spec["word"], t0) + off
        raise ValueError(f"bad time spec {spec}")
    return at


def find_onset(words, anchor, t0, t1):
    """Onset of `anchor`; if it is not spoken word-for-word, try shorter prefixes."""
    for k in range(len(anchor), 1, -1):
        try:
            return words.onset(anchor[:k], t0, t1)
        except KeyError:
            continue
    return t0


def build(cfg):
    words = Words(cfg)
    at = make_resolver(words)
    n = len(words.L)
    end = words.t["duration"]
    plan = {"end": end}

    # captions: one per caption entry, shown from its line start to the next caption
    caps = []
    for i, c in enumerate(cfg.get("captions", [])):
        start = 0.0 if i == 0 else words.line_start(c["line"])
        nxt = cfg["captions"][i + 1]["line"] if i + 1 < len(cfg["captions"]) else n + 1
        stop = end if nxt > n else words.line_start(nxt)
        t1 = stop
        anchors = c.get("anchors", {})
        parts = []
        for key in ("top", "big", "pill"):
            if not c.get(key):
                continue
            on = find_onset(words, anchors.get(key, c[key].split()[0]), words.line_start(c["line"]), t1)
            parts.append({"kind": key, "text": c[key], "onset": on})
        caps.append({"start": start, "end": stop, "parts": parts})
    plan["captions"] = caps

    # zoom keyframes: alternate wide / punch-in on every line unless given
    z = cfg.get("zoom", {})
    pattern = z.get("pattern", [1.0, 1.14])
    keys = z.get("per_line") or [pattern[i % len(pattern)] for i in range(n)]
    plan["zoom"] = {"keys": [[0.0 if i == 0 else words.line_start(i + 1), keys[i]] for i in range(n)],
                    "ease": z.get("ease", 0.5), "lead": z.get("lead", 0.15),
                    "anchor": z.get("anchor", [0.5, 0.33]), "drift": z.get("drift", 0.015)}

    # b-roll clips
    br = []
    for b in cfg.get("broll", []):
        s = at(b["at"])
        e = at(b["until"]) if "until" in b else s + b["duration"]
        br.append({**b, "start": s, "end": e})
    plan["broll"] = br

    # info cards
    cards = []
    for c in cfg.get("cards", []):
        s, e = at(c["from"]), at(c["to"])
        hl = [[s, []]] + [[at(h["at"]), h["rows"]] for h in c.get("highlights", [])]
        cards.append({"card": c.get("card", 0), "start": s, "end": e, "highlights": sorted(hl)})
    plan["cards"] = cards

    with open(work(cfg, "plan.json"), "w", encoding="utf-8") as f:
        json.dump(plan, f, ensure_ascii=False, indent=1)
    return plan


if __name__ == "__main__":
    cfg = load_config(sys.argv[1])
    p = build(cfg)
    for c in p["captions"]:
        print(f"{c['start']:6.2f}", " | ".join(f"{x['text']}@{x['onset']}" for x in c["parts"]))
    for b in p["broll"]:
        print(f"b-roll {b['start']:.2f}-{b['end']:.2f} {b['file']}")
    for c in p["cards"]:
        print(f"card   {c['start']:.2f}-{c['end']:.2f}")
