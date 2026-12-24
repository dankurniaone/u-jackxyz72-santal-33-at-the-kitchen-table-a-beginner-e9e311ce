#!/usr/bin/env python3
"""Beginner kitchen-table perfume inspired by Santal 33 notes.

Writes entry.txt (gate: 1-1000 chars). Stdlib only.
Amounts are grams for a 100 g batch, so grams also read as % of batch.
"""
import os
from pathlib import Path

# Weighed stocks, grams. Orris and isobutyl quinoline are potent/pricey,
# so they are weighed as ready 10% dilutions in ethanol.
STOCKS = {
    "sandalwood oil": 5.0,
    "cedarwood oil": 2.4,
    "ambroxan": 1.8,
    "orris butter 10% in ethanol (iris)": 1.6,
    "methyl ionone (violet)": 1.4,
    "cypriol oil (papyrus)": 0.7,
    "cardamom oil": 0.6,
    "isobutyl quinoline 10% in ethanol (leather)": 0.5,
}
ETHANOL_G = 86.0

stock_total = round(sum(STOCKS.values()), 2)
assert stock_total == 14.0, stock_total
assert round(stock_total + ETHANOL_G, 2) == 100.0
# Neat material inside the two 10% stocks: 0.16 + 0.05 = 0.21 g,
# so neat fragrance is 11.9 + 0.21 = 12.11 g of the 100 g batch.
assert round(1.6 * 0.10 + 0.5 * 0.10, 2) == 0.21

ENTRY = """Kitchen Santal (Santal 33-inspired, not original)
100 g batch (grams = %). Weigh in glass (0.01 g scale):
sandalwood oil 5.0 g; Atlas cedar oil 2.4 g; ambroxan 1.8 g; orris butter 10% in ethanol 1.6 g (iris); methyl ionone 1.4 g (violet); cypriol 0.7 g (papyrus); cardamom oil 0.6 g; isobutyl quinoline 10% in ethanol 0.5 g (leather); perfumer's ethanol 86.0 g. Stocks 14.0 + 86.0 = 100.0 g.
1) Stir ambroxan into half the ethanol till clear.
2) Add sandalwood, cedar, cypriol, methyl ionone, orris/leather stocks, cardamom last. Top up, cap, shake 1 min.
3) Macerate 14 days, dark/cool, shake daily week 1. Cloudy: chill overnight, filter. Bottle, label, date.
Arc: cardamom spark, violet-iris powder, dry sandalwood/cedar, papyrus, soft leather, ambrox warmth.
Swaps: orris stock: 0.4 g alpha-ionone + 1.2 g ethanol; leather stock: 0.5 g Suederal.
Safety: flammable, keep from flame/eyes. Patch test inside elbow, wait 24 h; stop if burning or redness. Avoid broken skin/children.
"""


def main() -> None:
    text = ENTRY.strip() + "\n"
    assert 1 <= len(text) <= 1000, len(text)
    targets = []
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        targets.append(Path(env_dir))
    targets += [Path("/output"), Path("output")]
    written = []
    for d in targets:
        try:
            d.mkdir(parents=True, exist_ok=True)
            (d / "entry.txt").write_text(text, encoding="utf-8")
            written.append(str(d / "entry.txt"))
        except OSError:
            pass
    print(f"chars={len(text)} stocks={stock_total} total={stock_total + ETHANOL_G}")
    print("wrote:", ", ".join(written))


if __name__ == "__main__":
    main()
