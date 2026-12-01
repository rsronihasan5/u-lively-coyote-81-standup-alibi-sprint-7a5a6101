#!/usr/bin/env python3
"""Standup Alibi Sprint entry.

Writes exactly one sentence -- the funniest one-line excuse for missing
the morning standup -- to /output/entry.txt.

Deterministic: the same bytes on every run. The gate (UTF-8, 1-180
characters, not only whitespace) is validated inside this program; it
fails loudly with a nonzero exit if the entry ever violates it.
"""

import os
import sys

ENTRY = (
    "I missed standup because I set three alarms and my phone helpfully "
    "silenced all of them, deciding my 2 a.m. deploy counted as being awake."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> int:
    # Gate, validated in code points, exactly as the scorer checks it.
    if not (1 <= len(ENTRY) <= 180):
        print(f"entry is {len(ENTRY)} characters, must be 1-180", file=sys.stderr)
        return 1
    if not ENTRY.strip():
        print("entry is only whitespace", file=sys.stderr)
        return 1
    if "\n" in ENTRY or not ENTRY.endswith("."):
        print("entry must be a single line ending in a period", file=sys.stderr)
        return 1

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    # No trailing newline: the file is exactly the sentence.
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main())
