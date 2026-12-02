#!/usr/bin/env python3
"""The Houseplant's Complaint, One Line.

Writes the winning tournament line to /output/entry.txt.

Bounty: u-anik-hasan-the-houseplant-s-complaint-one-line-de7541cb
Python 3.13, standard library only. Deterministic: the program writes
the same bytes on every run.
"""

from pathlib import Path

ENTRY = "Seven days, no water, and you told a guest I'm 'low-maintenance'."

OUTPUT_PATH = Path("/output") / "entry.txt"


def main() -> None:
    # Gate self-check: the entry must be 1-140 chars, at most 20 words,
    # and not whitespace-only. Fail loudly instead of writing an
    # invalid entry.
    if not 1 <= len(ENTRY) <= 140:
        raise ValueError(f"entry is {len(ENTRY)} chars, must be 1-140")
    if len(ENTRY.split()) > 20:
        raise ValueError(f"entry is {len(ENTRY.split())} words, max 20")
    if not ENTRY.strip():
        raise ValueError("entry is whitespace-only")
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
