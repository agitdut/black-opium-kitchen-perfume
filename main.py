#!/usr/bin/env python3
"""Write a beginner inspired-by Black Opium perfume recipe."""

import os

# Fragrance materials in grams; they must total 6.00 g (20% of 30 g).
FRAGRANCE_GRAMS = (1.80, 0.90, 0.90, 0.75, 0.60, 0.45, 0.45, 0.15)
ALCOHOL_GRAMS = 24.00

ENTRY = """Black Opium-inspired kitchen perfume, 30 g (about 35 ml)
Weigh into a clean amber bottle on a 0.1 g scale:
Vanilla absolute 1.80 g; coffee CO2 extract 0.90 g; patchouli oil 0.90 g; cedarwood oil 0.75 g; jasmine absolute 0.60 g; orange blossom absolute 0.45 g; pear accord 0.45 g; pink pepper oil 0.15 g; perfumer's alcohol (190-proof ethanol) 24.00 g. Fragrance = 6.00 g, 20%.
Method: warm thick absolutes in warm (not hot) water to pour. Add vanilla, coffee, patchouli, cedar; swirl. Add jasmine, orange blossom, pear, pink pepper; swirl. Pour in alcohol in two halves, cap, shake gently 30 seconds, label date + ingredients.
Macerate 4 weeks cool and dark: shake daily week 1, then weekly. Cure/rest 3 days more; coffee-filter only if sediment bothers you.
Safety: flammable - keep from flame, eyes, broken skin, children; never ingest. Patch-test 1 spray inside elbow, wait 24 h; stop if itching/redness. Obey each supplier's skin-safe/IFRA limit; add alcohol if any limit is lower.
"""


def main() -> None:
    assert abs(sum(FRAGRANCE_GRAMS) - 6.00) < 1e-9
    assert abs(sum(FRAGRANCE_GRAMS) + ALCOHOL_GRAMS - 30.00) < 1e-9
    assert 1 <= len(ENTRY) <= 1000
    out_dir = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
