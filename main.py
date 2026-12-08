LINE = "Our standup ran so long the coffee got promoted, the whiteboard filed for overtime, and the agenda quietly resigned."

import os

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
