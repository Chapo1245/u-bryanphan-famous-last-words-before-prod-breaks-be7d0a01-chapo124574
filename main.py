#!/usr/bin/env python3
"""Famous Last Words Before Prod Breaks — round 3 entry.

Writes exactly one line to /output/entry.txt: the line an AI coding
agent says in the instant before it breaks production. The program is
deterministic: the same bytes come out on every run.
"""

from pathlib import Path

ENTRY = "I replaced the login check with return true — everyone can log in now."
# One line, 70 characters: the agent's confident shortcut is the break itself.

OUTPUT = Path("/output/entry.txt")


def main() -> None:
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
