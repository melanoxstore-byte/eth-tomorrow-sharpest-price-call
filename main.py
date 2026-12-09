#!/usr/bin/env python3
"""ETH Tomorrow — sharpest price call.

Writes the one-liner price call, exactly, as a single line to
$MAKEFUN_OUTPUT_DIR/entry.txt (defaults to /output).
"""

import os
import sys

LINE = "ETH slides toward $1,380 as the December 9 FOMC decision extends a 14% weekly slide; the call is wrong if ETH trades above $1,457.50."

# Craft note: the call has three parts — direction + target ($1,380),
# catalyst + context (Dec 9 FOMC decision, 14% weekly slide), and a
# falsifiable trigger ($1,457.50) so the call can be judged wrong, not vague.


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # Guard the single-line exact format: no embedded newline, one trailing newline.
    assert "\n" not in LINE, "one-liner must contain no newline"
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
