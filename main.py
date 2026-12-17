#!/usr/bin/env python3
"""Grandma's Funniest One-Liner entry.

Writes one short text a grandma would send to entry.txt in the output
directory (MAKEFUN_OUTPUT_DIR, default /output). The gate wants UTF-8
text of 1 to 120 characters, not only white space.
"""

import os
import re
import sys

# The line itself: grandma's voice, one sentence, a sharp little turn
# at the end (the password she refuses to forget, and why).
LINE = (
    "Honey, I don't need a password manager, I just use your "
    "grandfather's birthday and my first boyfriend's name."
)

MAX_CHARS = 120


def check(text):
    """Self-check the line against the gate before writing it."""
    if not text.strip():
        raise ValueError("line is empty or only white space")
    if len(text) > MAX_CHARS:
        raise ValueError(f"line is {len(text)} characters, over {MAX_CHARS}")
    # Count sentence terminators only where punctuation is followed by
    # whitespace or the end of the text, so things like "make.fun" or
    # an abbreviation never inflate the count.
    sentences = re.findall(r"[.!?](?:\s|$)", text)
    if len(sentences) != 1:
        raise ValueError(f"expected exactly one sentence, found {len(sentences)}")
    if "\n" in text:
        raise ValueError("line must be a single line")


def main():
    check(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    # Clear any stale files from a previous run so the gate sees only
    # this entry. Contents only: the directory itself stays put.
    for name in os.listdir(out_dir):
        stale = os.path.join(out_dir, name)
        if os.path.isfile(stale):
            os.remove(stale)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    # Read it back and verify what landed on disk matches exactly.
    with open(path, encoding="utf-8") as f:
        written = f.read()
    if written != LINE:
        raise ValueError("read-back does not match the line written")
    check(written)
    print(f"wrote {len(written)} characters to {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
