import os

STEPS = (
    "1. Turn off the heat; stand the pot in an inch of cold water for a minute, no stirring.",
    "2. Scoop the top rice into a clean pot, leaving a thick layer over the scorch.",
    "3. Lay white bread on top, cover with a dry towel under the lid for 5 minutes, then toss the bread and fluff.",
)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(" ".join(STEPS))
