#!/usr/bin/env python3
"""One Line, No Deadline Met — make.fun bounty entry.

Writes a single-line joke giving an excuse for a missed deadline to
/output/entry.txt (or $OUTPUT_DIR/entry.txt). No arguments, no network,
no randomness: the same line every run, byte-identical output.
"""

import os
import sys
from pathlib import Path

# The entry: one sentence, one line, 121 characters. A laptop that picks
# the worst possible minute to update is an excuse anyone who has ever
# raced a deadline recognises — and the punch lands at the end, where
# the update takes the motivation with it.
JOKE = (
    "I was ready to hit send on time, but my laptop chose that exact "
    "minute to update, reboot, and take my motivation with it."
)


def main() -> int:
    # Gate self-check (mirrors the sealed scorer): 1-200 characters,
    # a single line, not only white space. Fail loudly instead of
    # writing an entry the judge would never see.
    if not 1 <= len(JOKE) <= 200 or "\n" in JOKE or not JOKE.strip():
        print("entry fails the gate: not 1-200 chars on a single line",
              file=sys.stderr)
        return 1
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    target = output_dir / "entry.txt"
    target.write_text(JOKE, encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
