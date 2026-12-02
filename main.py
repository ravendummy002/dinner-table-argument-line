#!/usr/bin/env python3
"""The Dinner Table Argument Line.

Writes one plain-text sentence to /output/entry.txt: an unpopular
opinion about food, sharp enough to start an argument at the dinner
table. Standard library only.
"""

import os

ENTRY = (
    "The ends of the bread loaf aren't the heel, they're the packaging, "
    "and we've all been politely eating cardboard to be nice."
)


def main() -> None:
    text = ENTRY.strip()
    assert text, "entry must not be empty"
    assert "\n" not in text, "entry must be a single line"
    assert text.count(".") == 1 and text.endswith("."), (
        "entry must be exactly one sentence"
    )
    words = text.split()
    assert len(words) <= 25, f"entry is {len(words)} words, over the 25-word cap"
    assert len(text) <= 180, f"entry is {len(text)} chars, over the 180-char cap"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
