import os

TEXT = """// TODO (2024): remove this hack before launch. The hack now has users, a roadmap, and two birthdays, so legally it's a feature."""

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT)
