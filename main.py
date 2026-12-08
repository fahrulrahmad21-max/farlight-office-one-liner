"""The Office One-Liner Open — make.fun bounty entry.

Writes a single 116-character office joke to /output/entry.txt.
"""

import os

# Named parts of the one-liner, joined into the final text.
SETUP = "Our standup ran so long the coffee got promoted, "
ESCALATION = "the whiteboard filed for overtime, "
PUNCH = "and the agenda quietly resigned."

LINE = SETUP + ESCALATION + PUNCH

# Gate: one line, 1-280 UTF-8 characters.
MAX_CHARS = 280
assert 1 <= len(LINE) <= MAX_CHARS, f"entry must be 1-{MAX_CHARS} chars, got {len(LINE)}"
assert "\n" not in LINE, "entry must be a single line"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
