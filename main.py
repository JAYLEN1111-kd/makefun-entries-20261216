import os

TEXT = """My bed said: you can't leave — the blanket just reached legally perfect temperature, and your alarm has no jurisdiction here."""

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT)
