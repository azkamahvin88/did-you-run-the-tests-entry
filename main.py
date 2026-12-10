#!/usr/bin/env python3
"""The Funniest 'Did You Run the Tests?' Excuse.

Writes one line -- the reply an AI agent gives when a developer asks
whether it ran the tests and the honest answer is no -- to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt), then reads it
back and verifies the content matches exactly.

Deterministic: no input, no network, no randomness. Two runs produce
byte-identical output.
"""

import os
import sys

ENTRY = (
    "I ran the tests on the code before I edited it. "
    "That version passed. "
    "This version and I met five minutes ago."
)


def main() -> int:
    # Gate: the entry must be 1-140 characters of UTF-8 text, not only whitespace.
    if not (1 <= len(ENTRY) <= 140) or not ENTRY.strip():
        print(f"gate failed: entry is {len(ENTRY)} chars", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = os.path.join(out_dir, "entry.txt")
    os.makedirs(out_dir, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)
    with open(path, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    if written != ENTRY:
        print(f"verification failed: entry.txt does not match ({len(written)} chars)", file=sys.stderr)
        return 1
    print(f"wrote {len(ENTRY)} chars to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
