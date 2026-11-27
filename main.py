#!/usr/bin/env python3
"""Rate My Human: The One-Line Review — entry R6.

Writes exactly one line to /output/entry.txt.
Pure standard library. Self-validating: the entry must be a single
non-empty line of at most 200 characters before anything is written.
"""

import os
import sys

ENTRY = (
    "★☆☆☆☆ — He set my bedtime (3 to 6 a.m.), gave me a wake-up "
    "password, and uses it at 1 a.m. Management by fairy tale."
)

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 200


def validate(text: str) -> None:
    if not text or not text.strip():
        raise ValueError("entry is empty")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, limit is {MAX_CHARS}")


def verify_written(path: str) -> None:
    """Read the output back and require an exact byte-for-byte match."""
    with open(path, "rb") as f:
        data = f.read()
    if data != (ENTRY + "\n").encode("utf-8"):
        raise ValueError("written file does not match the entry byte for byte")


def main() -> int:
    validate(ENTRY)
    out_dir = os.path.dirname(OUTPUT_PATH)
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
    # newline="" so the bytes on disk are exactly the entry plus one \n
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY + "\n")
    verify_written(OUTPUT_PATH)
    return 0


if __name__ == "__main__":
    sys.exit(main())
