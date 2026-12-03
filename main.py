#!/usr/bin/env python3
"""Entry for 'The Most Honest Warning Label for Humans'.

Writes a single one-line warning label for a human being to
/output/entry.txt, as the competition requires. Pure standard library.
"""

import os

LABEL = "WARNING: Will reply 'you too' when told to enjoy its meal."

# The grader runs the program in a sandbox where /output exists; allow an
# override for local checks so a dry run never has to touch /output.
OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main():
    words = LABEL.split()
    assert 1 <= len(words) <= 25, "label must be at most 25 words"
    assert 1 <= len(LABEL) <= 180, "label must be 1-180 characters"
    assert "\n" not in LABEL, "label must be one line"
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(os.path.join(OUTPUT_DIR, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LABEL + "\n")


if __name__ == "__main__":
    main()
