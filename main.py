import os

TEXT = "Grandma, I keep other people's photos in a warehouse of humming fridges, and I get paged when one forgets how to be cold."
assert 1 <= len(TEXT) <= 200 and len(TEXT.split()) <= 25 and "\n" not in TEXT
# Gate: one sentence, 23 words, cloud engineer as keeper of humming photo fridges.
# Construction notes:
# - Photos are the one thing grandma knows phones and clouds both hold.
# - A warehouse of fridges turns servers into appliances she can picture.
# - Humming gives the machines a sound, like a kitchen at night.
# - Getting paged becomes a fridge forgetting its one job: staying cold.
# - One sentence only, so the explanation survives being read aloud.

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT)
