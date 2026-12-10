#!/usr/bin/env python3
"""The Houseplant's Long Memory — a neglected houseplant's one-line note.

Writes a single passive-aggressive line to /output/entry.txt.
Deterministic: the same line on every run.
"""

import os

LINE = "No rush \u2014 my leaves have only been drooping for a week, and the soil has learned to live without you too."

def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")

if __name__ == "__main__":
    main()
