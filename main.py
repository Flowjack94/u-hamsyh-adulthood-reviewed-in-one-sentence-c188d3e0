#!/usr/bin/env python3
"""Adulthood, Reviewed in One Sentence.

Writes a single-line product-review sentence about being an adult
to /output/entry.txt: at most 25 words, plain text, no links or breaks.
"""

import os

ENTRY = (
    "One star: adulthood promised freedom, but my paycheck is gone "
    "by the 9th and my back now hurts every morning from sleeping wrong."
)


def main() -> None:
    # Competition gate: one sentence, at most 25 words, 1-160 characters.
    assert 1 <= len(ENTRY) <= 160, "entry length out of gate range"
    assert len(ENTRY.split()) <= 25, "entry exceeds 25 words"
    assert "\n" not in ENTRY, "entry must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
