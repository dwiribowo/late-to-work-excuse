import os

# Cold read: alarm jokes are guessable; the motivation-as-traffic twist lands last.
TEXT = "Sorry I'm late: traffic was fine, I was just stuck behind my motivation doing 12 in a 40."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT)
print(TEXT)
