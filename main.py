#!/usr/bin/env python3
"""One Word Monday — write the winning word to /output/entry.txt.

Design: the entry is one fixed word, chosen by a local pairwise
tournament over 16 original candidates scored against the judge's five
published criteria (see candidates.md in the build directory). The
program takes no input, makes no network or model call, and is fully
deterministic: every run writes the same bytes.
"""

import os
import sys

WORD = "DejaMonday"  # tournament winner: 74/75, see candidates.md


def main() -> int:
    # Enforce the published gate (1-16 UTF-8 characters, not only
    # whitespace) before writing, so a bad word fails loudly here
    # instead of being scored 0 by the sealed scorer.
    if not (1 <= len(WORD) <= 16 and WORD.strip()):
        raise ValueError("entry word fails the 1-16 character gate")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(WORD)
    return 0


if __name__ == "__main__":
    sys.exit(main())
