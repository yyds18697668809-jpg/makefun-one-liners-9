#!/usr/bin/env python3
"""Vibe Check — one-line entry for make.fun.

The judged line is ENTRY below. Running this script writes exactly that
one line to /output/entry.txt, where the grader reads it.
"""
from pathlib import Path

ENTRY = "My codebase gives off 'house where every owner added a room and nobody removed a wall' energy: 14 routers, 3 auth systems, and a front door that opens straight into the tests."

assert 1 <= len(ENTRY) <= 199, f"entry is {len(ENTRY)} chars, cap is 199"


def main() -> None:
    target = Path("/output/entry.txt")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(ENTRY, encoding="utf-8")
    target.chmod(0o644)


if __name__ == "__main__":
    main()
