import os

LINE = "Toast the bun, sear a salted beef patty, melt American cheese, add pickle, onion, ketchup, mustard, and eat it hot before it can get cold."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
