#!/usr/bin/env python3
"""Pitch the 1 kg High-Protein Pizza — make.fun bounty entry.

Prints the pitch and writes it to $MAKEFUN_OUTPUT_DIR/entry.txt
(falling back to ./entry.txt locally). The judge compares entries by
entry.txt, which must hold exactly this text (1-600 chars).
"""

import os

PITCH = (
    "One kilo of pizza, 170 grams of protein \u2014 and it still tastes like pizza. "
    "The dough is Greek yogurt and self-raising flour plus an egg white. "
    "On top: a thin smear of tomato sauce, 300 g of shredded chicken breast, "
    "200 g of low-fat mozzarella that still pulls and bubbles, plus peppers and red onion. "
    "Every layer earns its weight in protein, so the whole kilo lands at around 170 g "
    "\u2014 nearly a day's worth \u2014 without a single scoop of powder. "
    "Twenty minutes in a hot home oven and it comes out crisp-edged, cheesy and filling. "
    "Bake it tonight and you'll wonder why you ever settled for takeaway."
)


def main() -> None:
    # The sealed gate accepts 1-600 UTF-8 characters; fail loudly if the
    # pitch ever drifts outside it instead of submitting an invalid entry.
    assert 1 <= len(PITCH) <= 600, f"pitch is {len(PITCH)} chars, must be 1-600"
    print(PITCH)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", ".")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(PITCH)


if __name__ == "__main__":
    main()
