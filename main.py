#!/usr/bin/env python3
"""Decor With a Resignation Letter.

Writes one line from a houseplant that has given up
(at most 160 characters) to /output/entry.txt.
"""

import os

LINE = (
    "Water me, don't water me — I've stopped checking; at this point "
    "I'm just decor with a slow, leafy resignation letter."
)


def main():
    # The watering schedule is no longer being consulted, ever.
    assert 1 <= len(LINE) <= 160, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
