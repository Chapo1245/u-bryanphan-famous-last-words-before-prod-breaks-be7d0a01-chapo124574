#!/usr/bin/env python3
"""Famous Last Words Before Prod Breaks — make.fun entry.

Writes one line to /output/entry.txt: the sentence a coding agent
says in the instant right before it breaks production.

Deterministic: the same bytes on every run. Standard library only,
no input, no network, no randomness.
"""

from pathlib import Path

LINE = "Don't worry, I already tested it \u2014 in production, just now, by accident."

OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
