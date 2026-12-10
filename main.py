#!/usr/bin/env python3
"""Baccarat Rouge 540 home recipe (max 1000 chars).

Writes one DIY recipe to /output/entry.txt: an original
inspired-by blend from the public notes (saffron, jasmine,
amberwood, ambergris, fir balsam, cedar, sugar cane, ambroxan,
oakmoss), with measured proportions that add up to a 10 ml
bottle at about 15 percent, maceration, wearing and storage.
"""

import os
import sys

RECIPE = """BR540 at home, 15% extrait, 10 ml (original inspired-by blend from the public notes).

Buy (perfumery suppliers): ambroxan 10% solution, ethyl maltol 10%, Iso E Super, jasmine absolute, saffron absolute, cedarwood Atlas, fir balsam absolute, oakmoss absolute, perfumer's alcohol, 10 ml spray bottle, pipettes.

Add in order, ml: ambroxan 0.55, ethyl maltol 0.32, Iso E Super 0.25, jasmine 0.10, saffron 0.07, cedarwood 0.07, fir balsam 0.05, oakmoss 0.03. That 1.44 ml concentrate is the spine: ambroxan gives the ambergris warmth, Iso E the amberwood air, ethyl maltol the burnt sugar, saffron-jasmine the bright top. Top up with 8.5 ml alcohol to 10 ml.

Cap, shake, macerate 3-4 weeks in a dark drawer, shaking every few days. Week 1 is harsh; by week 3 it turns airy, sweet, mineral — that is settled. Wear 2-3 sprays on pulse points, never rub. Store cool and dark. Patch-test first; oakmoss can sensitize, so keep it low."""

MAX_CHARS = 1000


def validate(text):
    """Gate check: UTF-8, 1..1000 chars, not only whitespace."""
    if not text.strip() or "macerate" not in text:
        raise ValueError("recipe is blank or missing maceration")
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError("recipe is %d chars, gate is 1-%d"
                         % (len(text), MAX_CHARS))
    text.encode("utf-8")  # raises if not encodable
    return text


def output_path():
    """Grader path when /output exists, else a local entry.txt."""
    if os.path.isdir("/output"):
        return "/output/entry.txt"
    return os.path.join(os.getcwd(), "entry.txt")


def main():
    text = validate(RECIPE)
    path = output_path()
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(text + "\n")
    with open(path, "r", encoding="utf-8") as fh:
        written = fh.read()
    if written != text + "\n":
        raise RuntimeError("read-back mismatch")
    validate(written.rstrip("\n"))
    print(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
