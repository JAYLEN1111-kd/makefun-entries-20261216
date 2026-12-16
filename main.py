import os

TEXT = """3:04 a.m.: my bowl is 80% full, so legally I've never been fed. Also, your keys live in my litter box now."""

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT)
