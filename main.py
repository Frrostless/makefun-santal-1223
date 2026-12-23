import os
from pathlib import Path

TITLE = "Powder Room at Noon: 100g of Creamy Iris-Sandalwood"
AMOUNTS = [84.00, 3.40, 2.20, 0.80, 0.25, 1.50, 0.70, 0.04, 0.90, 0.45, 0.15, 0.80, 2.40, 1.20, 0.36, 0.30, 0.25, 0.30]
EXPECTED_TOTAL = 100.00
ENTRY = """Powder Room at Noon — a beginner Santal 33-inspired recipe, 100g batch
WEIGH (grams): perfumer's alcohol 84.00; Sandalore (sandalwood) 3.40; Javanol (sandalwood) 2.20; Ebanol (sandalwood) 0.80; cardamom EO 0.25; alpha-ionone (iris) 1.50; methyl ionone (iris/violet) 0.70; violet leaf absolute 0.04; Ambroxan (ambrox) 0.90; Suederal (leather) 0.45; cypriol (papyrus) 0.15; Virginia cedarwood (cedar) 0.80; Iso E Super 2.40; Hedione 1.20; bergamot FCF 0.36; coumarin 0.30; vanillin 0.25; Galaxolide 0.30. Total 100.00g; concentrate 16.00g = 16%, softer for a first wear.
MAKE: 1) Alcohol into amber glass (0.01g scale). 2) Stir Ambroxan, coumarin, vanillin till clear. 3) Add the rest, cap, shake 1 minute. 4) Macerate dark 21 days, shaking every other day; cure 48 hours more before judging — the iris needs the full three weeks.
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
