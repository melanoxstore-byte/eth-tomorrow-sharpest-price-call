#!/usr/bin/env python3
"""Check that main.py meets the ETH Tomorrow bounty gate.

Gate checked (sealed scorer, brief):
  1. main.py exits successfully, from any working directory.
  2. /output/entry.txt is UTF-8 text of 1 to 240 characters.
  3. The text is not only white space, and is one or two sentences.
  4. Two runs produce byte-identical output (deterministic).
  5. Brief content rules: one direction (no hedge words), one named
     catalyst (the December 9 FOMC decision), one exact invalidation
     price (a single $ amount with cents, no range).

Local runs use a temporary output directory via MAKEFUN_OUTPUT_DIR,
since /output belongs to the grader's sandbox.

Usage:
    python3 check.py
"""

import os
import re
import subprocess
import sys
import tempfile
from pathlib import Path

MAX_CHARS = 240

EXPECTED = (
    "ETH slides toward $1,380 as the December 9 FOMC decision extends "
    "a 14% weekly slide; the call is wrong if ETH trades above $1,457.50."
)

HEDGE_WORDS = ["maybe", "might", "could", "possibly", "perhaps",
               "on the other hand", "either way", "unclear"]


def run_once(out_dir: Path) -> Path:
    env = dict(os.environ, MAKEFUN_OUTPUT_DIR=str(out_dir))
    here = Path(__file__).resolve().parent
    result = subprocess.run(
        [sys.executable, str(here / "main.py")],
        capture_output=True,
        text=True,
        env=env,
        check=False,
    )
    if result.returncode != 0:
        print(f"FAIL: main.py exited with code {result.returncode}")
        print(result.stderr, end="")
        sys.exit(1)
    if result.stderr:
        print(f"FAIL: main.py wrote to stderr: {result.stderr!r}")
        sys.exit(1)
    entry = out_dir / "entry.txt"
    if not entry.is_file():
        print("FAIL: main.py wrote no entry.txt")
        sys.exit(1)
    return entry


def sentence_count(text: str) -> int:
    # Strip decimal numbers first so "$1,457.50" is not a sentence end.
    stripped = re.sub(r"\d\.\d+", "", text)
    return sum(stripped.count(t) for t in ".!?")


def main() -> int:
    with tempfile.TemporaryDirectory() as tmp:
        first = run_once(Path(tmp) / "run1").read_bytes()
        second = run_once(Path(tmp) / "run2").read_bytes()

    if first != second:
        print("FAIL: two runs produced different output")
        return 1

    try:
        text = first.decode("utf-8")
    except UnicodeDecodeError:
        print("FAIL: entry.txt is not UTF-8 text")
        return 1

    body = text[:-1] if text.endswith("\n") else text
    if text.endswith("\n\n") or "\n" in body:
        print("FAIL: entry.txt must be exactly one line")
        return 1
    if not 1 <= len(body) <= MAX_CHARS:
        print(f"FAIL: entry is {len(body)} chars, must be 1-{MAX_CHARS}")
        return 1
    if not body.strip():
        print("FAIL: entry is only white space")
        return 1
    if body != EXPECTED:
        print(f"FAIL: entry differs from the intended call:\n{body!r}")
        return 1

    n_sent = sentence_count(body)
    if not 1 <= n_sent <= 2:
        print(f"FAIL: entry has {n_sent} sentences, must be 1-2")
        return 1

    lowered = body.lower()
    for word in HEDGE_WORDS:
        if word in lowered:
            print(f"FAIL: hedge word present: {word!r}")
            return 1
    if "december 9 fomc" not in lowered:
        print("FAIL: catalyst (December 9 FOMC decision) missing")
        return 1
    prices = re.findall(r"\$\d[\d,]*\.\d{2}", body)
    if prices != ["$1,457.50"]:
        print(f"FAIL: invalidation must be exactly $1,457.50, got {prices}")
        return 1
    if "slides toward" not in lowered:
        print("FAIL: direction (slides toward) missing")
        return 1

    print(f"OK: 1 line, {len(body)} chars (gate 1-{MAX_CHARS}), "
          f"{n_sent} sentence, deterministic")
    print(f"OK: direction + catalyst + exact invalidation $1,457.50")
    print(f"OK: {body}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
