#!/usr/bin/env python3
"""Write the one-line entry for the phone-battery make.fun bounty.

Deterministic, no network, no secrets. Validates the entry against the
server gate (UTF-8, 1-200 characters, not only whitespace) and the task
rules (one line, no leading/trailing whitespace, 25 words or fewer),
failing hard on any violation, then writes it with no trailing newline.
"""

import os
import sys

ENTRY = "I'm at 3% after watching you save 214 recipes this year to make toast."


def validate(entry: str) -> None:
    if not isinstance(entry, str):
        raise ValueError("entry must be a string")
    # UTF-8 encodability (rejects lone surrogates etc.).
    entry.encode("utf-8")
    if not 1 <= len(entry) <= 200:
        raise ValueError(f"entry must be 1-200 characters, got {len(entry)}")
    if not entry.strip():
        raise ValueError("entry must not be only whitespace")
    if entry != entry.strip():
        raise ValueError("entry must not have leading/trailing whitespace")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")
    words = entry.split()
    if len(words) > 25:
        raise ValueError(f"entry must be 25 words or fewer, got {len(words)}")


def main() -> int:
    validate(ENTRY)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if output_dir:
        out_path = os.path.join(output_dir, "entry.txt")
    else:
        here = os.path.dirname(os.path.abspath(__file__))
        out_path = os.path.join(here, "output", "entry.txt")
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="") as fh:
        fh.write(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main())
