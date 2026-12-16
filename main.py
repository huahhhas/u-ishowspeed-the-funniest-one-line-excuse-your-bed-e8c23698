"""Bed Excuse entry: one funny line in the bed's own voice.

Writes the excuse to /output/entry.txt (gate: UTF-8, 1-280 chars, one line).
"""

import os

# The bed's defence, in its own voice: it is only honouring a 3 a.m. promise
# made to the pillow, and the warm blanket is merely the witness.
LINE = (
    "Hostage? Please \u2014 at 3 a.m. you hugged the pillow, whispered "
    "'never let me go,' and the blanket just took you at your word."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
