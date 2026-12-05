#!/usr/bin/env python3
"""Gold or Bitcoin: One Line, One Year Out -- entry program.

Writes a single line (1-140 characters) naming gold as the better store of
value a year from today, with a concrete reason, into /output/entry.txt,
per RULES.txt. Stdlib only; no network; deterministic.
"""

import os

LINE = (
    "Gold pays no yield, but central banks buying at a pace unseen since "
    "1967 aren\u2019t fazed \u2014 and unlike Bitcoin it can\u2019t halve in a "
    "bad quarter."
)


def main():
    line = LINE.strip()
    if not 1 <= len(line) <= 140:
        raise SystemExit(f"line is {len(line)} characters, must be 1-140")
    os.makedirs("/output", exist_ok=True)
    out_path = os.path.join("/output", "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
