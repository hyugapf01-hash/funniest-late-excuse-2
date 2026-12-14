#!/usr/bin/env python3
"""Write the funniest one-line late excuse to /output/entry.txt."""

import os

ENTRY = "Sorry I'm late — my GPS said 'recalculating' in such a disappointed tone that I had to pull over and apologize to it."


def main() -> None:
    # One sentence, 117 characters, no trailing newline.
    assert len(ENTRY) == 117, len(ENTRY)
    assert "\n" not in ENTRY
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
