"""Emit the competition entry: one line pitching the worst pizza topping.

The entry is a single line written to $MAKEFUN_OUTPUT_DIR/entry.txt.
Standard library only.
"""

import os

HOOK = "Try our wet-sponge topping."
LOSSES = ("the sauce", "the cheese", "your will to live")

LINE = HOOK + " It absorbs " + ", ".join(LOSSES[:-1]) + ", and " + LOSSES[-1] + ".\n"

# Competition cap: the entry line itself must stay within 200 characters.
MAX_LINE_CHARS = 200


def write_entry() -> str:
    if len(LINE.rstrip("\n")) > MAX_LINE_CHARS:
        raise ValueError("entry line exceeds 200 characters")
    target_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
    os.makedirs(target_dir, exist_ok=True)
    entry_path = os.path.join(target_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8", newline="\n") as out:
        out.write(LINE)
    return entry_path


if __name__ == "__main__":
    write_entry()
