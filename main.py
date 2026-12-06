#!/usr/bin/env python3
"""Last Slice, One Line — make.fun entry.

Writes a single line, in the voice of the last slice of pizza left in
the box that nobody took, to /output/entry.txt. Deterministic: the same
text every run, no network, no input files.
"""

import os

LINE = "Three hours in this box and nobody wants me \u2014 I'm cold, I'm the last slice, and I still believe in you."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
