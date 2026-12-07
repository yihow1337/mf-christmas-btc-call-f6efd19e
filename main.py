#!/usr/bin/env python3
"""Emit the Christmas Day 2026 Bitcoin call to $MAKEFUN_OUTPUT_DIR/entry.txt.

The analysis lives in entry.txt beside this file, so prose edits never touch
code. The gate accepts UTF-8 of 1-800 characters that is not purely blank, so
the write is checked against those bounds first and the run fails loudly
rather than shipping an artifact the scorer would mark invalid.
"""

import os
import sys

GATE_MAX_CHARS = 800

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "entry.txt")


def load_entry() -> str:
    """Read the analysis and prove it clears the gate before anything is written."""
    with open(SOURCE, "r", encoding="utf-8") as fh:
        text = fh.read()
    if not text.strip():
        raise SystemExit("entry.txt is empty or only whitespace")
    if len(text) > GATE_MAX_CHARS:
        raise SystemExit("entry.txt is %d chars, over the %d limit" % (len(text), GATE_MAX_CHARS))
    return text


def main() -> int:
    text = load_entry()

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")

    # Fixed bytes on every run: same source, explicit UTF-8, no newline translation.
    with open(target, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)

    print("wrote %s (%d chars, %d bytes)" % (target, len(text), len(text.encode("utf-8"))))
    return 0


if __name__ == "__main__":
    sys.exit(main())
