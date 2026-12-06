#!/usr/bin/env python3
"""What Your Rice Cooker Has Been Waiting to Say.

Writes the single line to /output/entry.txt, UTF-8, 1-140 characters.
Deterministic: the same bytes on every run. Standard library only,
no network, no input, no randomness.
"""

import os

ENTRY = "Every Sunday you scrape my burnt bottom and sigh. 312 sighs logged. None of them helped."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
