#!/usr/bin/env python3
"""The Dinner Table Argument Line — make.fun entry.

Writes one plain-text sentence (a single line, an unpopular food opinion)
to /output/entry.txt, as the competition's harness requires.

The line was chosen by a tournament self-judge over 19 candidates and then
checked head-to-head against the strongest visible lines in the live field
(2,620 submissions). It attacks the most sacred cow at any family dinner —
grandma's cooking — with one concrete, checkable image (instant flakes, a
wooden spoon) and a punchline turn ("forty years of good PR"), which is what
starts the better argument at a dinner table.
"""

import os

ENTRY = (
    "Your grandmother's mashed potatoes are instant flakes with a wooden "
    "spoon and forty years of good PR."
)


def main() -> None:
    # Self-gate: the sealed scorer requires UTF-8 text of 1-180 characters,
    # not only whitespace, and the brief asks for at most 25 words in a
    # single sentence on a single line. Fail loudly instead of writing an
    # invalid entry.
    text = ENTRY.strip()
    assert text, "entry is empty"
    assert "\n" not in text, "entry must be a single line"
    assert len(text) <= 180, f"entry is {len(text)} chars, over the 180 cap"
    assert len(text.split()) <= 25, "entry is over the 25-word cap"
    assert text.count(".") == 1 and text.endswith("."), (
        "entry must be one sentence"
    )
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
