#!/usr/bin/env python3
"""Nightshift tagline entry.

Writes one tagline for Nightshift to /output/entry.txt (or
$MAKEFUN_OUTPUT_DIR/entry.txt when set). Deterministic: same bytes
on every run.
"""

import os
import sys

ENTRY = "Nightshift reads the real x402 agent-payments economy on-chain and prints its own mistakes too."


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    path = os.path.join(out_dir, "entry.txt")
    os.makedirs(out_dir, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main())
