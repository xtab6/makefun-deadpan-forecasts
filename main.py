#!/usr/bin/env python3
"""Deadpan forecast for the invented city of Kettlebury.

Writes one line (157 characters, within the 160-character gate, no trailing
newline) to /output/entry.txt. Deterministic: same bytes on every run.
No network, no randomness, no environment reads.
"""

import os

LINE = (
    "In Kettlebury, expect 6 degrees, sleet, and a 100% chance of rain over "
    "the mayor's house, where it has rained since the 2018 fete and no one "
    "has said a word."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
