#!/usr/bin/env python3
"""Score a hook on 5 checks. Standard library only.

Checks adapted from Jake Schincariol's MIT-licensed hook scorer
(licence text: jake-schincariol-license.txt). Code here is a rewrite.
MIT, Daniel Bello.

Usage: score_hook.py "your hook text"   (or pipe text on stdin)
"""
import json
import re
import sys

FULL, HALF = 20, 10

CURIOSITY = [
    "why", "how", "secret", "mistake", "nobody", "never", "stop", "until",
    "the one", "what happens", "truth", "quietly", "instead", "wrong",
]
FILLER = [
    "in today's world", "in this video", "hey guys", "welcome to",
    "i'm excited", "game changer", "game-changer", "really great",
    "amazing", "revolutionary", "best ever", "we think", "just wanted to",
    "unlock your potential", "take it to the next level",
]


def words(text):
    return re.findall(r"[A-Za-z0-9'’$%.-]+", text)


def check_specific(text):
    if re.search(r"\d", text):
        return FULL, "has a number"
    tokens = words(text)[1:]
    if any(t[:1].isupper() and t.lower() != "i" for t in tokens):
        return HALF, "names something, but no number"
    return 0, "no concrete detail"


def check_curiosity(text):
    low = text.lower()
    hits = [k for k in CURIOSITY if re.search(r"\b" + re.escape(k) + r"\b", low)]
    if "?" in text or len(hits) >= 2:
        return FULL, "open loop or question"
    if hits:
        return HALF, "hint of an open loop (" + hits[0] + ")"
    return 0, "no open loop"


def check_reader(text):
    if re.search(r"\b(you|your|you're|you'll|yours)\b", text.lower()):
        return FULL, "speaks to the reader"
    return 0, "never says you or your"


def check_short(text):
    n = len(words(text))
    if n <= 12:
        return FULL, "reads in one breath (%d words)" % n
    if n <= 20:
        return HALF, "a little long (%d words)" % n
    return 0, "too long (%d words)" % n


def check_clean(text):
    low = text.lower()
    hits = [f for f in FILLER if f in low]
    if not hits:
        return FULL, "no filler"
    if len(hits) == 1:
        return HALF, "filler: " + hits[0]
    return 0, "filler: " + ", ".join(hits)


CHECKS = [
    ("specific", check_specific),
    ("curiosity", check_curiosity),
    ("reader", check_reader),
    ("short", check_short),
    ("clean", check_clean),
]


def score(text):
    results = {}
    total = 0
    for name, fn in CHECKS:
        pts, why = fn(text)
        results[name] = {"score": pts, "max": FULL, "reason": why}
        total += pts
    return {"hook": text, "total": total, "out_of": FULL * len(CHECKS), "checks": results}


def main():
    text = " ".join(sys.argv[1:]).strip() or sys.stdin.read().strip()
    if not text:
        sys.exit("Usage: score_hook.py \"hook text\"")
    print(json.dumps(score(text), indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
