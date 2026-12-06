#!/usr/bin/env python3
"""What You'd Do With Your Last $100 — make.fun entry.

Writes one line (<=280 chars) to /output/entry.txt: exactly what the
entrant would spend their last $100 on, and why. Deterministic: the same
bytes on every run.
"""

import hashlib
import os

ENTRY = (
    "I'd spend my last $100 buying my grandfather's watch back from the "
    "pawnshop, $87, and a $13 bus ticket home \u2014 because I sold it to "
    "eat in March, and I'd rather be buried wearing it than buried full."
)

# The split must add up to the last $100 exactly: $87 watch + $13 bus.
AMOUNTS = (87, 13)


def main() -> None:
    text = ENTRY.strip()
    if not 1 <= len(text) <= 280:
        raise ValueError(f"entry must be 1-280 chars, got {len(text)}")
    if sum(AMOUNTS) != 100:
        raise ValueError(f"amounts must sum to 100, got {AMOUNTS}")
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    digest = hashlib.sha256(text.encode("utf-8")).hexdigest()
    print(f"wrote {path} ({len(text)} chars, sha256 {digest})")


if __name__ == "__main__":
    main()
