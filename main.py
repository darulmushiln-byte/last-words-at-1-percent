#!/usr/bin/env python3
"""Last Words at 1 Percent — make.fun entry.

Writes the phone's final one-liner to /output/entry.txt: a single line of
UTF-8 text, 1-200 characters, in the phone's own voice as its battery
touches 1%. The joke is a confession: the phone admits it never really
reached a full charge, and only claimed it had so its owner would stop
obsessively checking the battery percentage.
"""

import os
from pathlib import Path

LINE = (
    "I never actually reached 100%. I just said that so you'd stop "
    "checking every 0.5%. Goodbye."
)


def validate(line: str) -> None:
    """Enforce the gate the sealed scorer applies: 1-200 chars, one line."""
    if not line.strip():
        raise ValueError("entry must not be blank")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not 1 <= len(line) <= 200:
        raise ValueError(f"entry is {len(line)} chars, must be 1-200")


def main() -> None:
    validate(LINE)
    out_dir = Path(os.environ.get("ENTRY_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
