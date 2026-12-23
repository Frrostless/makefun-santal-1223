import os
from pathlib import Path

TITLE = "Green Spice, Dry Cedar: 100g at a Bold 20%"
AMOUNTS = [80.00, 4.20, 2.00, 1.00, 0.60, 1.00, 0.08, 1.30, 0.60, 0.35, 1.40, 3.60, 1.80, 0.60, 0.30, 0.60, 0.25, 0.15, 0.17]
EXPECTED_TOTAL = 100.00
ENTRY = """Green Spice, Dry Cedar — a beginner Santal 33-inspired recipe, 100g batch
WEIGH (grams): perfumer's alcohol 80.00; Sandalore (sandalwood) 4.20; Javanol (sandalwood) 2.00; Ebanol (sandalwood) 1.00; cardamom EO 0.60; alpha-ionone (iris) 1.00; violet leaf absolute 0.08; Ambroxan (ambrox) 1.30; Suederal (leather) 0.60; cypriol (papyrus) 0.35; Virginia cedarwood (cedar) 1.40; Iso E Super 3.60; Hedione 1.80; bergamot FCF 0.60; elemi 0.30; Haitian vetiver 0.60; coumarin 0.25; vanillin 0.15; Galaxolide 0.17. Total 100.00g; concentrate 20.00g = 20%, bold — one spray to start.
MAKE: 1) Alcohol into amber glass (0.01g scale). 2) Stir Ambroxan, coumarin, vanillin till clear. 3) Add base and heart, cardamom/violet last; shake 1 minute. 4) Macerate dark 14 days, shaking daily; cure 7 more days. Strip-test at day 7 and 21.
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
