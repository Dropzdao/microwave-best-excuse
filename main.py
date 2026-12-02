#!/usr/bin/env python3
"""The Microwave's Best Excuse — make.fun bounty entry.

Writes one line, the excuse the microwave offers when the food comes
out cold but the plate has been turning the whole time, to entry.txt.
"""

import os
import sys

ENTRY = "I kept the plate spinning for two whole minutes because stopping now would only prove I forgot the heating part."

MIN_ENTRY_LEN = 1
MAX_ENTRY_LEN = 600


def validate_entry(text: str) -> str:
    """Reject entries outside the 1-600 character gate."""
    if not MIN_ENTRY_LEN <= len(text) <= MAX_ENTRY_LEN:
        raise ValueError(
            f"entry must be {MIN_ENTRY_LEN}-{MAX_ENTRY_LEN} characters, "
            f"got {len(text)}"
        )
    return text


def write_entry(text: str) -> None:
    """Write the validated entry line to entry.txt."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)


def main() -> None:
    try:
        entry = validate_entry(ENTRY)
        write_entry(entry)
    except (OSError, ValueError) as exc:
        print(f"error: could not write entry: {exc}", file=sys.stderr)
        raise SystemExit(1)


if __name__ == "__main__":
    main()
