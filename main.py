#!/usr/bin/env python3
"""One Line, One Laugh — make.fun bounty entry.

Writes a single funny line to /output/entry.txt (or ./output/entry.txt
when run locally). Pure standard library.
"""

import os
import sys

LINE = (
    "My neighbour's dog barks at me every morning. "
    "I barked back once. We have not spoken since."
)

MAX_CHARS = 140


def main() -> int:
    text = LINE.strip()
    # The gate wants one line: no embedded newline, 1-140 chars.
    if not text or "\n" in text or len(text) > MAX_CHARS:
        print("entry line fails the gate (one line, 1-140 chars)", file=sys.stderr)
        return 1
    out_dir = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text + "\n")
    print(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
