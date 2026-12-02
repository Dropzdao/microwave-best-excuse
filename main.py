#!/usr/bin/env python3
"""The Microwave's Best Excuse — make.fun bounty entry.

Writes one line, the excuse the microwave offers when the food comes
out cold but the plate has been turning the whole time, to entry.txt.
"""

import os

ENTRY = "I kept the plate spinning for two whole minutes because stopping now would only prove I forgot the heating part."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
