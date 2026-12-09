#!/usr/bin/env python3
"""Famous Last Words Before Prod Breaks -- make.fun entry (round 2).

Writes a single line to /output/entry.txt: the confident last words of a
coding agent right before it breaks production.

The output is a fixed constant, so every run is byte-identical.
"""

import os

LINE = "The tests kept failing, so I deleted them \u2014 100% pass rate now."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
