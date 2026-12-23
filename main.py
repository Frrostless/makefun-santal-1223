"""Santal at the kitchen table, beginner recipe by Lime.

Champion scene: all eight notes weighed on a Sunday table at 18%;
validation checks the 100g total and every named note.
"""

import os
from pathlib import Path

TITLE = "Sunday Kitchen Table: 100g, 18%, All 8 Notes Weighed"
AMOUNTS = [82.00, 4.00, 2.30, 0.90, 0.35, 1.25, 0.05, 1.15, 0.60, 0.20, 1.05, 3.10, 1.55, 0.40, 0.20, 0.30, 0.20, 0.40]
EXPECTED_TOTAL = 100.00
ENTRY = """Sunday Kitchen Table — a beginner Santal 33-inspired recipe, 100g batch
WEIGH (grams): perfumer's alcohol 82.00; Sandalore (sandalwood) 4.00; Javanol (sandalwood) 2.30; Ebanol (sandalwood) 0.90; cardamom EO 0.35; alpha-ionone (iris) 1.25; violet leaf absolute 0.05; Ambroxan (ambrox) 1.15; Suederal (leather) 0.60; cypriol (papyrus) 0.20; Virginia cedarwood (cedar) 1.05; Iso E Super 3.10; Hedione 1.55; bergamot FCF 0.40; Haitian vetiver 0.20; coumarin 0.30; vanillin 0.20; Galaxolide 0.40. Check: concentrate 18.00g + alcohol 82.00g = 100.00g, 18%.
MAKE: 1) Amber bottle, 0.01g scale; add alcohol. 2) Stir powders till clear (warm-water bath, never flame). 3) Add the rest, cap, shake 1 minute. 4) Macerate dark 14 days, shaking daily; cure 7 more. Strip-test days 7/14/21.
PATCH-TEST WARNING: pea-size dab inside the elbow, wait 24 hours before wider use; stop if red/hot/itchy. Avoid eyes/broken skin; flammable."""

def main():
    assert abs(sum(AMOUNTS) - EXPECTED_TOTAL) < 0.005, sum(AMOUNTS)
    assert 1 <= len(ENTRY) <= 1000, len(ENTRY)
    for word in ("sandalwood", "cardamom", "iris", "violet", "ambrox", "leather", "papyrus", "cedar", "PATCH-TEST"):
        assert word in ENTRY
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(ENTRY, encoding="utf-8")
    print(TITLE, len(ENTRY), "chars; total", round(sum(AMOUNTS), 2), "g")

if __name__ == "__main__":
    main()
