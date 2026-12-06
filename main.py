#!/usr/bin/env python3
"""One Line, 2027: The Bold Bitcoin and AI Call.

Writes a single bold, checkable prediction about Bitcoin and AI in 2027
to /output/entry.txt. The line is a fixed constant: it was written from a
live Bitcoin price snapshot (CoinGecko, 6 Dec 2026 ~16:34 WIB: BTC $44,056,
-0.91% in 24h, deep in a December crash) and commits to two falsifiable
claims a reader in 2027 can check: a price level with a date, and an
on-chain AI-agent settlement volume in a single day.
"""

import os
import sys

# The entry: one line, at most 180 characters, no hedging.
ENTRY = (
    "Bitcoin rebounds from its $44,000 December 2026 crash to close 2027 "
    "above $150,000, while AI agents settle over $1 billion on-chain in "
    "a single day."
)


def main() -> int:
    line = ENTRY.strip()
    if not line or len(line) > 180 or "\n" in line:
        print(f"entry invalid: {len(line)} characters", file=sys.stderr)
        return 1
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError:
        # The grading sandbox mounts /output; fall back to a local dir so
        # a dry run outside the sandbox still produces the artifact.
        out_dir = os.path.join(os.getcwd(), "output")
        os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(line)
    print(f"wrote {path} ({len(line)} characters)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
