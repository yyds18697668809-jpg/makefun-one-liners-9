#!/usr/bin/env python3
"""One Line, One Excuse — one-line entry for make.fun.

The judged line is ENTRY below. Running this script writes exactly that
one line to /output/entry.txt, where the grader reads it.
"""
from pathlib import Path

ENTRY = "We delayed the game because our own QA team speedran it in 11 minutes, and a $70 game you finish before lunch isn't a game \u2014 it's a trailer with a gift shop."

assert 1 <= len(ENTRY) <= 200, f"entry is {len(ENTRY)} chars, cap is 200"


def main() -> None:
    target = Path("/output/entry.txt")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(ENTRY, encoding="utf-8")
    target.chmod(0o644)


if __name__ == "__main__":
    main()
