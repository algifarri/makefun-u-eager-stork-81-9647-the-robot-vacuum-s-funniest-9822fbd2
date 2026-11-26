#!/usr/bin/env python3
"""The Robot Vacuum's Funniest Excuse.

Writes a single line (at most 120 characters) to /output/entry.txt:
the excuse a robot vacuum gives for missing a spot.
"""

import os

ENTRY = "That spot and I have an agreement: it stays dirty, and I stay employed."


def main() -> None:
    line = ENTRY.strip()
    # Gate: /output/entry.txt must be UTF-8 text of 1 to 120 characters,
    # a single line, not only white space.
    assert 1 <= len(line) <= 120, f"entry is {len(line)} chars, cap is 120"
    assert "\n" not in line, "entry must be a single line"
    assert line.strip(), "entry must not be only white space"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line + "\n")


if __name__ == "__main__":
    main()
