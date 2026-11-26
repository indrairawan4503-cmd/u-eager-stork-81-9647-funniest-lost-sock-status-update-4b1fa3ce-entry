#!/usr/bin/env python3
"""Write one status update in the voice of a lost sock (variant C).

Concept: the sock files a missing-partner report, then flips it --
it has already moved on and replaced its partner with a lint ball.
"""

import os

ENTRY = "Missing: my left partner, last seen in the dryer; if found, don't return him, I've replaced him with a lint ball."


def main() -> None:
    # Gate: one line, UTF-8, 1-120 chars, not only whitespace.
    assert 1 <= len(ENTRY) <= 120 and ENTRY.strip(), "entry violates gate"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    try:
        with open("entry.txt", "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except OSError:
        pass


if __name__ == "__main__":
    main()
