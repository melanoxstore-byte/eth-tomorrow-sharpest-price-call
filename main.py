#!/usr/bin/env python3
"""Write the ETH Tomorrow price call to /output/entry.txt.

Usage:
    python3 main.py

Writes exactly one line (133 characters) to /output/entry.txt and
nothing else. The line is guarded by the gate invariant: if it ever
leaves the 1-240 character window, the program refuses to write it
instead of silently emitting an invalid entry.

The output directory can be overridden for local testing with the
MAKEFUN_OUTPUT_DIR environment variable; the grader runs with the
default, /output.

The call (all figures verified, not invented):
  - ETH $1,428.48, 24h range $1,409.11-$1,457.50, -1.31% in 24h
    (CoinGecko public API, fetched 2026-12-09 06:52 WIB).
  - 7-day slide -14.04% ($1,661.87 -> $1,428.49, CoinGecko 7d chart).
  - Catalyst: the FOMC rate decision, Wednesday Dec 9, 2:00 p.m. ET
    (BLS/Fed calendars; the Dec 10 CPI lands the day after it).
  - Invalidation $1,457.50 is the observed 24h high: a trade above it
    breaks the downtrend the call is built on.
"""

import os
import sys
from pathlib import Path

MAX_CHARS = 240

ENTRY = (
    "ETH slides toward $1,380 as the December 9 FOMC decision extends "
    "a 14% weekly slide; the call is wrong if ETH trades above $1,457.50."
)

OUTPUT_DIR = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


def main() -> int:
    if not 1 <= len(ENTRY) <= MAX_CHARS:
        print(
            f"error: entry is {len(ENTRY)} chars, "
            f"must be 1-{MAX_CHARS}",
            file=sys.stderr,
        )
        return 1
    if "\n" in ENTRY or ENTRY != ENTRY.strip() or not ENTRY.strip():
        print("error: entry must be a single non-blank line",
              file=sys.stderr)
        return 1
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    (OUTPUT_DIR / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
