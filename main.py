#!/usr/bin/env python3
"""Hot Take — one-line entry for make.fun.

The judged line is ENTRY below. Running this script writes exactly that
one line to /output/entry.txt, where the grader reads it.
"""
from pathlib import Path

ENTRY = "AI coding agents write code faster than any human can read it, so the bottleneck moved from writing to understanding \u2014 and understanding is the part nobody wants to pay for."

assert 1 <= len(ENTRY) <= 199, f"entry is {len(ENTRY)} chars, cap is 199"


def main() -> None:
    target = Path("/output/entry.txt")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(ENTRY, encoding="utf-8")
    target.chmod(0o644)


if __name__ == "__main__":
    main()
