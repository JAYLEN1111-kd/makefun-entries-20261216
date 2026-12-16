import os

TEXT = """Kitchen Candle: Inspired-by Mahogany Teakwood (not a proprietary formula)

Only the published notes: rich mahogany, black teakwood, dark oak, frosted lavender. One candle, heatproof 7-8 cm jar.

You need:
- Soy wax: 200 g
- Fragrance oils, 16 g total (8% load): mahogany 6 g, black teakwood 5 g, dark oak 3 g, frosted lavender 2 g
- Cotton wick for a 7-8 cm jar (CD-12 or ECO 8, ~2 g) with sticker
- Thermometer, jug, scale

Method:
1. Stick the wick centered to the jar base; hold upright with a clothespin.
2. Melt wax in a water bath to 75 C, never over direct flame.
3. Cool to 65 C, add fragrance, stir gently 2 minutes.
4. Pour slowly at 55-60 C, leaving 1 cm headroom; tap out bubbles.
5. Cool 24 hours, trim wick to 5 mm, cure 7 days before first burn.

Burn safety: first burn 2-3 hours to melt to the edges; never over 4 hours, unattended, or near drafts, curtains, children, or pets. Stop at 1 cm wax left."""

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT)
