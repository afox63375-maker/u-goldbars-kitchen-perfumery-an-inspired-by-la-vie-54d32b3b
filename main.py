"""Kitchen Belle: a small inspired-by perfume recipe for beginners.

The program writes one short recipe text to entry.txt in the output
directory chosen by the grader (MAKEFUN_OUTPUT_DIR, else /output).
Only the Python standard library is used.
"""

import os

# Opening lines: title, honest inspired-by framing, and what to buy.
OPENING = [
    "Kitchen Belle: A 20-Gram Inspired-By Blend",
    "An original inspired-by blend from public notes only, not the proprietary formula.",
    "Use ready-made fragrance oils/absolutes for each note; weigh on a 0.01g scale.",
]

# The nine public notes, grouped by layer, each weighed in grams.
# Concentrate: 0.70 + 0.60 + 0.30 + 0.40 (base) + 0.50 + 0.40 + 0.40
# (heart) + 0.30 + 0.40 (top) = 4.00g, plus 16.00g ethanol = 20.00g.
LAYERS = [
    "Top: blackcurrant 0.30g, pear 0.40g.",
    "Heart: iris 0.50g, jasmine 0.40g, orange blossom 0.40g.",
    "Base: praline 0.70g, vanilla 0.60g, patchouli 0.30g, tonka bean 0.40g.",
    "Concentrate 4.00g (20%); ethanol 96% 16.00g. Total 20.00g.",
]

# Mixing order is base, then heart, then top, so the heaviest gourmand
# notes dissolve first and the bright top notes go in last.
STEPS = [
    "1. Weigh base oils into a clean glass bottle, then heart, then top.",
    "2. Add ethanol, cap, shake gently 30 seconds.",
    "3. Macerate cool and dark 14 days; shake daily the first week.",
    "4. Rest 2 days, filter if cloudy, pour into an atomizer.",
]

# The recipe ends with exactly this one patch-test safety note.
PATCH_TEST = (
    "Patch test: dab inner wrist, wait 24 hours; "
    "do not use if it stings or reddens."
)


def recipe_text():
    """Join every line with newlines and end with a final newline."""
    lines = OPENING + LAYERS + STEPS + [PATCH_TEST]
    return "\n".join(lines) + "\n"


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(recipe_text())


if __name__ == "__main__":
    main()
