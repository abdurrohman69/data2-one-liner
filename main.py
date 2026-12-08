#!/usr/bin/env python3
"""Entry for 'Why Every Variable Is Now data2: The One-Liner'.

Writes exactly one line to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR)
and prints the same line to stdout. Python stdlib only, deterministic,
no network, no randomness.
"""

import os

LINE = (
    "I renamed every variable to data2 so the diff would look small. "
    "The diff is now the architecture."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
