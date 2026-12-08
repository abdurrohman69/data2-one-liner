#!/usr/bin/env python3
"""Entry for 'Why Every Variable Is Now data2: The One-Liner'.

Writes exactly one line to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR)
and prints the same line to stdout. Python stdlib only, deterministic,
no network, no randomness.
"""

import os

LINE = (
    "data was taken, so I renamed every variable data2; technically, "
    "I resolved the naming conflict 4,000 times."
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
