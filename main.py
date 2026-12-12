import os

excuse = (
    "I left early; my taxi driver took a shortcut through his old "
    "neighborhood to show me where he learned to swim."
)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(excuse + "\n")
