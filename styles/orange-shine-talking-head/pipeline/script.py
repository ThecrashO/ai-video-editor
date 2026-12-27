"""Read the marked-up transcript lines.

  "AI can be [very wrong] sometimes"    [..]  orange keyword
  "never [!trust it blindly]"           [!..] orange keyword + eased punch-in zoom
  "first part | second part"            |     force a new caption card

A card normally ends after its keyword; short cards are merged later (plan.py).
"""
import re

_PART = re.compile(r"\[(!?)([^\]]+)\]|([^\[\]]+)")


def parse(lines):
    """-> tokens in spoken order: {line, card, t, key, punch, at} (`at` = character offset in the clean line)."""
    toks = []
    for li, line in enumerate(lines, 1):
        card, pos = 0, 0
        for chunk in line.split("|"):
            for bang, key, plain in _PART.findall(chunk):
                words = [key.strip()] if key else plain.split()
                for w in words:
                    toks.append({"line": li, "card": (li, card), "t": w, "key": bool(key),
                                 "punch": bool(bang), "at": pos})
                    pos += len(w) + 1
                if key:
                    card += 1
            card += 1
    return toks


def clean(lines):
    """Lines without markup, words joined by single spaces (matches the `at` offsets)."""
    out = [[] for _ in lines]
    for t in parse(lines):
        out[t["line"] - 1].append(t["t"])
    return [" ".join(w) for w in out]
