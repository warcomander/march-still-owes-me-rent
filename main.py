#!/usr/bin/env python3
"""Your Pillow's Funniest One-Line Complaint About You.

Writes the pillow's one-line complaint (75 characters, one sentence)
to entry.txt in $MAKEFUN_OUTPUT_DIR, falling back to /output.
"""
import os

ENTRY = "I can taste your last three breakups, and the March one still owes me rent."


def main() -> None:
    assert 1 <= len(ENTRY) <= 160 and "\n" not in ENTRY
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
