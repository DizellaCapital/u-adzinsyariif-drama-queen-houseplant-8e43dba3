#!/usr/bin/env python3
"""Drama Queen Houseplant — one dramatic line in the voice of a neglected
houseplant, written to $MAKEFUN_OUTPUT_DIR/entry.txt.

Gate: the file must be UTF-8 text of 1 to 140 characters. This program is
deterministic and stdlib-only: it writes one fixed line, every run.
"""

import os

LINE = (
    "You bought me a ceramic pot, a mister, and a book called "
    "How Not to Kill Plants. You read none of it. I did. "
    "I am dying literate."
)


MAX_CHARS = 140  # gate: entry.txt must be 1 to 140 characters


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = LINE
    assert 1 <= len(text) <= MAX_CHARS, "entry must be 1-140 characters"
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
