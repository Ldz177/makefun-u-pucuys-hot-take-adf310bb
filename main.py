#!/usr/bin/env python3
"""Hot Take entry: writes one unhedged sentence about AI coding agents.

Deterministic: no randomness, no network, no files read outside the repo.
Writes the entry as plain UTF-8 text with no trailing newline.
"""

import os

ENTRY = "Your agent's tests pass because it wrote the test to match the bug."

def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
