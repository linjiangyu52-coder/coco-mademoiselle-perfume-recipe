#!/usr/bin/env python3
"""Write a short DIY perfume recipe inspired by Coco Mademoiselle's notes.

The blend is built base-first in the bottle, the way the scent wears
in reverse: patchouli and musk anchor it, rose and lychee bloom in
the middle, and Sicilian orange with bergamot flash on top.
"""

import os

RECIPE = """Lychee Coat, Orange Scarf - a 10 ml inspired-by spray

You need: a 10 ml atomiser, a pipette, 9 ml perfumer's alcohol
(or 190-proof vodka), and the oils below.

Base first, into the bottle: 4 drops patchouli, 2 vetiver, 3 vanilla,
4 white musk fragrance oil. Roll the bottle 10 seconds.
Heart: 6 drops May rose, 4 jasmine, 5 lychee fragrance oil - the
juicy twist fresh lychee cannot give you in alcohol.
Top: 8 drops Sicilian orange, 6 bergamot FCF. Fill, shake.

Rest dark 7 days, shaking daily; test on paper on day 3.
Too sharp? Add 2 vanilla. Too sweet? Add 2 bergamot.
Wear two sprays on your coat, not your neck: citrus opens bright,
rose-lychee blooms, patchouli-musk stays like a clean coat lining.
Patch-test first. Inspired-by, not the original formula.
"""


def main() -> None:
    text = RECIPE.strip() + "\n"
    if not 1 <= len(text) <= 800:
        raise ValueError(f"recipe is {len(text)} characters, cap is 800")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(text)
    print(f"wrote {len(text)} characters to /output/entry.txt")


if __name__ == "__main__":
    main()
