#!/usr/bin/env python3
"""Entry generator for The Funniest 2030 Prediction in One Line.

Why the joke works: the humour comes from a sharp, specific contrast
between near-future machine competence and timeless human incompetence.
In 2030 a car parallel parking itself in 8 seconds is entirely
believable -- self-parking is already arriving -- so the setup reads as
a plausible prediction rather than science fiction. The punchline then
flips the power dynamic: the car, having just performed a manoeuvre
many drivers dread, politely asks why folding one fitted sheet takes
its owner 20 minutes. The two numbers do the heavy lifting -- 8 seconds
of flawless automation against 20 minutes of wrestling elastic corners
-- and fitted sheets are a universally recognised, wholesome domestic
struggle, so almost every reader has personally lost that fight. The
car is not mocking or threatening; it is genuinely puzzled, which keeps
the tone warm and self-deprecating instead of dystopian, and the single
sentence keeps the prediction punchy enough to land in one read.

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
