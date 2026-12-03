#!/usr/bin/env python3
"""Funniest Late Excuse: One Sentence, Judged.

Writes a single-sentence late excuse (147 chars) to /output/entry.txt.
The excuse must be one sentence, 1-199 UTF-8 chars, non-blank.
"""

import os

ENTRY = (
    "Sorry I'm late \u2014 my GPS rerouted me through a wedding, a parade, "
    "and a goat auction, and by the time I escaped I was technically in "
    "another county."
)


def main() -> None:
    # Competition gate: one sentence, 1-199 chars, non-blank.
    assert 1 <= len(ENTRY) <= 199, f"entry length {len(ENTRY)} out of range"
    assert ENTRY.strip(), "entry must not be blank"
    assert ENTRY.count(".") == 1 and ENTRY.endswith("."), "must be one sentence"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"Wrote {len(ENTRY)} chars to /output/entry.txt")


if __name__ == "__main__":
    main()
