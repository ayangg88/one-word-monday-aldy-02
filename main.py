import os

# "Mondread" — Monday + dread, one word for Monday.
WORD = "Mondread"

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(WORD)
