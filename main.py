import os

TEXT = """I hit snooze because my dream was mid-meeting and leaving without saying goodbye felt rude."""

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT)
