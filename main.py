import os

TEXT = "Grandma, I keep other people's photos in a warehouse of humming fridges, and I get paged when one forgets how to be cold."
assert 1 <= len(TEXT) <= 200 and len(TEXT.split()) <= 25 and "\n" not in TEXT
# Gate: one sentence, 23 words, cloud engineer as keeper of humming photo fridges.

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT)
