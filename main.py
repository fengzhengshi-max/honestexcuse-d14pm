#!/usr/bin/env python3
"""The Honest Excuse: one line for the boss, written to /output/entry.txt."""

import os

LINE = (
    "Sorry, honestly I wasn't blocked: I spent two days dreading the one "
    "awkward email the whole job depended on, then sent it this morning "
    "in four minutes."
)

assert 1 <= len(LINE) <= 280


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
