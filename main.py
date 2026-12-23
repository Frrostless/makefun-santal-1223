import os
from pathlib import Path

TITLE = "Leather Notebook, First Blend: 100g at 18%"
AMOUNTS = [82.00, 3.80, 2.00, 1.00, 0.35, 1.10, 0.50, 0.05, 1.10, 0.65, 0.25, 1.10, 3.00, 1.60, 0.50, 0.50, 0.30, 0.20]
EXPECTED_TOTAL = 100.00
ENTRY = """Leather Notebook, First Blend — a beginner Santal 33-inspired recipe, 100g batch
WEIGH (grams): perfumer's alcohol 82.00; Sandalore (sandalwood) 3.80; Javanol (sandalwood) 2.00; Ebanol (sandalwood) 1.00; cardamom EO 0.35; alpha-ionone (iris) 1.10; methyl ionone (iris/violet) 0.50; violet leaf absolute 0.05; Ambroxan (ambrox) 1.10; Suederal (leather) 0.65; cypriol (papyrus) 0.25; Virginia cedarwood (cedar) 1.10; Iso E Super 3.00; Hedione 1.60; bergamot FCF 0.50; Haitian vetiver 0.50; coumarin 0.30; vanillin 0.20. Total 100.00g; fragrance concentrate 18.00g = 18%.
MAKE: 1) Alcohol into a clean amber bottle (0.01g scale). 2) Stir in Ambroxan, coumarin, vanillin till clear. 3) Add the rest, cap, shake 1 minute. 4) Macerate dark 14 days, shaking daily; cure 7 more days. Test on a paper strip first.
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
