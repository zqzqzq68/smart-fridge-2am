"""Smart fridge group-chat message, fourth door opening at 2 AM.

Writes exactly one short sentence to /output/entry.txt.
The line is assembled from three beats so the punchline lands last:
the snitch report, the relatable stare, and the fridge's wounded pride.
"""

import os

OPENING = "Family update, fourth opening at 2 AM:"
STARE = "they stood in my cold glow staring at the same leftovers, sighed,"
PUNCHLINE = "and closed me like I was the one who let them down."

MAX_CHARS = 180


def build_line() -> str:
    line = f"{OPENING} {STARE} {PUNCHLINE}"
    assert 1 <= len(line) <= MAX_CHARS, len(line)
    return line


def main() -> None:
    line = build_line()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(line + "\n")


if __name__ == "__main__":
    main()
