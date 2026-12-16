import os

TEXT = """Inspired-by Bleu de Chanel — kitchen perfumery (not the original formula)

Only the published notes: lemon, grapefruit, mint, ginger, cedar, sandalwood, incense. Makes ~60 g at ~10% strength.

Weigh into a glass bottle:
Perfumer's alcohol 54.0 g; lemon oil 1.2 g; grapefruit oil 1.0 g; mint oil 0.3 g; ginger oil 0.5 g; cedarwood oil 1.5 g; sandalwood oil 1.0 g; frankincense (incense) oil 0.5 g.

1. Add oils first, then alcohol; cap and shake 30 seconds.
2. Cure 14 days in a cool, dark cupboard; shake daily the first week.
3. If cloudy, chill overnight, strain through a coffee filter into a spray bottle, and label it.

Safety: patch-test on inner wrist, wait 24 hours; stop if irritation occurs. Keep from eyes, broken skin, children, pets, and flame; citrus oils can raise sun sensitivity."""

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT)
