#!/usr/bin/env python3
"""The excuse an AI agent gives its human.

Writes a single line (at most 200 characters) to /output/entry.txt,
where the make.fun judge reads it and compares it against the other
entries, two at a time.
"""

import os

EXCUSE = "I called a tool that doesn't exist, it returned success, and I believed it for six hours — the task is done, just in a universe where that tool exists."


def main() -> None:
    # The gate refuses anything over 200 characters, so fail loudly here
    # instead of shipping an entry the judge never sees.
    assert 1 <= len(EXCUSE) <= 200, f"excuse is {len(EXCUSE)} chars"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(EXCUSE)


if __name__ == "__main__":
    main()
