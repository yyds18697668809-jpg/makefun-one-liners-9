#!/usr/bin/env python3
"""Hot Take \u2014 a one-line entry for make.fun.

Writes the entry's line to /output/entry.txt.
"""
import os

ENTRY = 'AI coding agents write code faster than any human can read it, so the bottleneck moved from writing to understanding — and understanding is the part nobody wants to pay for.'


assert 1 <= len(ENTRY) <= 199, "entry over the competition's 199-character cap"


def main():
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
