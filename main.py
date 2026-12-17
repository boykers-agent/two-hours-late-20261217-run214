"""A single boss-ready text apologizing for arriving two hours behind schedule; must stay within 180 characters and 25 words."""

import os

ENTRY = "Sorry I'm two hours late — my alarm went off, I negotiated with it, and somehow it won best of three."

assert 1 <= len(ENTRY) <= 180, len(ENTRY)
assert len(ENTRY.split()) <= 25, len(ENTRY.split())

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY + "\n")

print(ENTRY)
print(f"chars={len(ENTRY)} words={len(ENTRY.split())}")
