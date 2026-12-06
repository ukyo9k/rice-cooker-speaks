#!/usr/bin/env python3
"""What Your Rice Cooker Has Been Waiting to Say.

Writes the rice cooker's one line to /output/entry.txt
(or $MAKEFUN_OUTPUT_DIR/entry.txt).
Pure stdlib, no network, no secrets.
"""

import os

ENTRY = "Six years I've kept your rice warm, and you still lift my lid at 2 a.m. to check if I've been hiding a second dinner."


def main() -> None:
    line = ENTRY
    if not (1 <= len(line) <= 140):
        raise SystemExit(f"entry must be 1-140 chars, got {len(line)}")
    if not line.strip():
        raise SystemExit("entry must not be only whitespace")
    if "\n" in line or "\r" in line:
        raise SystemExit("entry must be a single line")

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(line)


if __name__ == "__main__":
    main()
