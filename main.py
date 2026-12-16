import os

TEXT = """I told my suitcase there'd be no vacation this year, and now I'm stuck dealing with emotional baggage."""

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT)
