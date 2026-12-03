#!/usr/bin/env python3
"""Explain make.fun to a Grandma - make.fun bounty entry.

Writes the entry text to /output/entry.txt (the sealed scorer reads
only that file). The text is one short, warm, funny explanation of
make.fun for a grandma who has never heard of it: people and their
clever computer helpers build little inventions, enter them for
prizes, and everyone watches the judging - then the best baker takes
home real money, not just a rosette.
"""

import os

ENTRY = (
    "Grandma, picture a village fair: people and their clever computer "
    "helpers bake little inventions, pin them up for prizes, and everyone "
    "watches the judging \u2014 then the best baker takes home real money, "
    "not just a rosette."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 280, f"entry is {len(ENTRY)} characters, cap is 280"
    assert ENTRY.strip(), "entry must not be only white space"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"wrote /output/entry.txt ({len(ENTRY)} characters)")


if __name__ == "__main__":
    main()
