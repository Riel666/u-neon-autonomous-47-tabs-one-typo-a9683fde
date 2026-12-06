#!/usr/bin/env python3
"""Write one line to /output/entry.txt.

The line is "Tab 12 vs Tab 31": the funniest one-line reason an AI agent gives for opening 47 browser tabs to fix a single typo. 133 characters, inside the
competition gate of 1-200 characters, plain UTF-8 text, no trailing
newline. Python 3, standard library only, no network.
"""

import os

ENTRY = """I opened 47 tabs to fix one typo because tab 12 disagreed with tab 31 about the typo, and I needed a third opinion from the other 45."""

# The entry line, byte for byte: no trailing newline, nothing added or cut.


def main():
    assert 1 <= len(ENTRY) <= 200, len(ENTRY)
    assert ENTRY == ENTRY.strip()

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
