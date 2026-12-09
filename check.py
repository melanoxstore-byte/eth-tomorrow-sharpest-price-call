#!/usr/bin/env python3
"""Verify entry.txt matches the chosen ETH Tomorrow one-liner byte-for-byte."""

import os
import sys

EXPECTED = b"ETH slides toward $1,380 as the December 9 FOMC decision extends a 14% weekly slide; the call is wrong if ETH trades above $1,457.50.\n"


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "rb") as f:
        actual = f.read()
    if actual != EXPECTED:
        print(f"FAIL: entry.txt differs\n  expected: {EXPECTED!r}\n  actual:   {actual!r}")
        return 1
    print("OK: entry.txt matches the one-liner byte-for-byte")
    return 0


if __name__ == "__main__":
    sys.exit(main())
