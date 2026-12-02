import os

os.makedirs("/output", exist_ok=True)

# One text from a thirsty houseplant to its owner after a week without water: one line, 18 words.
entry = "Day seven without water. You just watered the plastic one on the shelf and walked straight past me."

with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(entry)
