#!/usr/bin/env python3
"""One Line Only: The Late-for-Work Excuse.

Writes one original excuse line to entry.txt in the output directory
($MAKEFUN_OUTPUT_DIR, or /output when unset). The gate wants UTF-8 text
of 1 to 120 characters, a single line, not only whitespace.
"""

import os
import sys

# The entry: one original excuse line, 108 characters, single line.
ENTRY_LINE = "Sorry I'm late — the building's face scanner didn't recognise me before coffee, and honestly, neither did I."


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    line = ENTRY_LINE
    if not line.strip() or len(line) > 120 or "\n" in line or line != line.strip():
        print("entry line must be one non-blank line of 1-120 characters",
              file=sys.stderr)
        return 1
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
