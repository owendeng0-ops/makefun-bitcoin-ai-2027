#!/usr/bin/env python3
"""One Line for 2027: Bitcoin and AI — entry program.

Writes the single line to /output/entry.txt.
Gate: UTF-8 text, 1-200 characters, not only whitespace.
"""
import os

LINE = (
    "By 2027, AI agents will hold the keys and Bitcoin will hold the "
    "receipts: machines doing the spending, humans finally reading the bill."
)


def main():
    # Gate: 1-200 characters, not only whitespace.
    assert 1 <= len(LINE) <= 200 and LINE.strip()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
