#!/usr/bin/env python3
"""Texts From Your Future Self — entry program.

Writes one funny text message from the writer's future self to
/output/entry.txt: exactly one line, under 200 characters.
"""

import os

TEXT = (
    "It's me, future you. Stop saving the good towels for guests. "
    "It's 2041, no guest ever came, and the towels have unionized."
)


def main() -> None:
    assert 1 <= len(TEXT) <= 200, f"entry must be 1-200 chars, got {len(TEXT)}"
    assert "\n" not in TEXT, "entry must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
