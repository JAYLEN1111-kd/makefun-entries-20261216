import os

TEXT = """2:07 a.m. — it's me, your bank account. A $189 air fryer shaped like a race car? Bold. I'm down to $43 and emotional damage. Next time, sleep on it. Literally."""

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT)
