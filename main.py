#!/usr/bin/env python3
"""Vibe Check \u2014 a one-line entry for make.fun.

Writes the entry's line to /output/entry.txt.
"""
import os

ENTRY = "My codebase gives off 'house where every owner added a room and nobody removed a wall' energy: 14 routers, 3 auth systems, and a front door that opens straight into the tests."


assert 1 <= len(ENTRY) <= 199, "entry over the competition's 199-character cap"


def main():
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
