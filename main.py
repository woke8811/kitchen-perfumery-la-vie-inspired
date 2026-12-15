#!/usr/bin/env python3
"""Kitchen Perfumery: An Inspired-by La Vie Est Belle Recipe.

Writes one short DIY perfume recipe (<= 800 chars) to
/output/entry.txt, built only from the public notes: blackcurrant and
pear on top; iris, jasmine and orange blossom in the heart; praline,
vanilla, patchouli and tonka bean at the base. Every ingredient is in
grams and the amounts add up to a 20.0 g blend a beginner can mix.
"""
import os

RECIPE = """Inspired-by La Vie Est Belle, kitchen blend (20.0 g total, original, public notes only)
Top: blackcurrant absolute 0.4 g, pear accord 1.2 g
Heart: iris butter 0.8 g, jasmine absolute 1.0 g, orange blossom absolute 0.8 g
Base: praline accord 2.4 g, vanilla extract 3.0 g, patchouli oil 0.6 g, tonka bean absolute 1.2 g
Carrier: perfumer's alcohol 8.6 g
Mix: weigh the base into a clean glass bottle, add the heart, then the top; swirl. Pour in the alcohol in two parts, cap, shake 30 seconds. Macerate in a cool dark cupboard 14 days, shaking daily the first week, then rest 48 hours and filter through a coffee filter if cloudy.
Patch test: dab one diluted drop inside the elbow, wait 24 hours, and do not wear it if redness or itching appears."""
CAP = 800

# Revision guard: the weighed amounts really do add up to the stated
# 20.0 g, and the recipe keeps its maceration and patch-test steps.
GRAMS = [0.4, 1.2, 0.8, 1.0, 0.8, 2.4, 3.0, 0.6, 1.2, 8.6]
assert abs(sum(GRAMS) - 20.0) < 1e-9, f"amounts sum to {sum(GRAMS)} g"
assert "Macerate" in RECIPE and "Patch test" in RECIPE


def main():
    assert 1 <= len(RECIPE) <= CAP, f"recipe is {len(RECIPE)} chars, cap {CAP}"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()
