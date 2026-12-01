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
    # Atomic write with read-back: the file is exactly the sentence, and
    # a failed or partial write is caught here instead of reaching the
    # grader. No trailing newline: the file is exactly the sentence.
    tmp_path = OUTPUT_PATH + ".tmp"
    with open(tmp_path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    os.replace(tmp_path, OUTPUT_PATH)
    with open(OUTPUT_PATH, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    if written != ENTRY:
        print("error: read-back mismatch", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
