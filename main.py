#!/usr/bin/env python3
"""One Line, 2027.

Writes a single sharp, bold sentence predicting Bitcoin in 2027 to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt when set).

Pure standard library; no network, no secrets, no input files.
"""

import os
import sys

LINE = (
    "Bitcoin hits $250,000 in 2027, and the uncle who called it a scam "
    "at every family dinner will quietly ask which coin to buy first."
)


def main() -> int:
    text = LINE.strip()
    if not text or len(text) > 200 or "\n" in text:
        print(
            f"entry must be one line of 1-200 characters, got {len(text)}",
            file=sys.stderr,
        )
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)
    print(f"wrote {len(text)} characters to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
