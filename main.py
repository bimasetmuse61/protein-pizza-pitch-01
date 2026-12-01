"""Pitch the 1 kg High-Protein Pizza.

Writes one short, deterministic pitch to /output/entry.txt.
Standard library only.
"""

import os

PITCH = (
    "One kilo of pizza. 120 grams of protein. Yes, really. "
    "Start with a crust of 300g Greek yoghurt and 200g self-raising flour "
    "\u2014 no yeast, no waiting, it rolls out in five minutes. "
    "Spread passata, then 150g part-skim mozzarella and 120g shredded "
    "chicken breast over the top, with a handful of spinach and a drizzle "
    "of olive oil. Into a 240\u00b0C home oven for 12 minutes and it comes "
    "out blistered, golden and properly cheesy. One kilo, four big slices, "
    "about 30g of protein each \u2014 a whole pizza that eats like a cheat "
    "meal and works like a gym meal. Bake it tonight. Your macros will "
    "thank you."
)


def main() -> None:
    text = PITCH.strip()
    assert 1 <= len(text) <= 600, f"pitch length {len(text)} out of range"
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
