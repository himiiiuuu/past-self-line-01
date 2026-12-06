#!/usr/bin/env python3
"""One Line to Your Past Self Before That Trade.

Writes exactly one warning line to /output/entry.txt (or
$MAKEFUN_OUTPUT_DIR/entry.txt when set). Deterministic: the same bytes
on every run, no trailing newline, so the file is one line of 99
characters / 101 bytes.

The trade: longing SOL at $70.90 with 10x leverage on 3 Dec 2026, just
before it wicked down to $62.35 -- a ~12% drop that liquidates a 10x
long and blows straight through any stop.
"""

import os

LINE = "Hey \u2014 don't long SOL at $70.90 with 10x, the wick to $62.35 is coming and your stop won't save you."

def main():
    if not 1 <= len(LINE) <= 280:
        raise SystemExit("entry must be 1-280 characters, got %d" % len(LINE))
    if LINE.strip() != LINE or "\n" in LINE or "\r" in LINE:
        raise SystemExit("entry must be a single non-blank line")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    # Verify the write round-trips byte-identically (guards against
    # partial writes or encoding surprises); output bytes unchanged.
    with open(out_path, "rb") as f:
        if f.read() != LINE.encode("utf-8"):
            raise SystemExit("entry.txt does not match expected bytes")

if __name__ == "__main__":
    main()
