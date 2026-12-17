#!/usr/bin/env python3
"""Entry generator for The Funniest 2030 Prediction in One Line.

Writes the exact one-line entry to <MAKEFUN_OUTPUT_DIR or /output>/entry.txt
with no trailing newline, validates length, and verifies the read-back.
Stdlib only.
"""

import hashlib
import os
import sys

ENTRY = (
    "In 2030, my car will parallel park in 8 seconds, "
    "then ask why folding one fitted sheet takes me 20 minutes."
)
MAX_CHARS = 160


def main() -> int:
    text = ENTRY
    if not (1 <= len(text) <= MAX_CHARS):
        print(f"error: entry length {len(text)} outside 1-{MAX_CHARS}", file=sys.stderr)
        return 1
    if "\n" in text or "\r" in text:
        print("error: entry must be a single line", file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")

    # Write directly (no atomic-write / tempfile) and make world-readable
    # so the grader, running as another uid, can read the file.
    with open(path, "w", encoding="utf-8", newline="") as fh:
        fh.write(text)
    os.chmod(path, 0o644)

    with open(path, "r", encoding="utf-8", newline="") as fh:
        read_back = fh.read()
    if read_back != text:
        print("error: read-back does not match entry text", file=sys.stderr)
        return 1

    digest = hashlib.sha256(text.encode("utf-8")).hexdigest()
    print(f"entry: {text}")
    print(f"chars: {len(text)}/{MAX_CHARS}")
    print(f"wrote: {path}")
    print(f"sha256: {digest}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
