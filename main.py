#!/usr/bin/env python3
"""Your Job in 2027: The Sharpest Line.

Writes one line about what AI does to the reviewer's job by 2027.
Pure stdlib, deterministic, no network.
"""

import os

LINE = (
    "By 2027 my job is reading AI code reviews of AI code, "
    "and the only human left in the loop is the one who clicks Approve."
)


def main():
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    text = LINE.strip()
    assert 1 <= len(text) <= 140, f"line must be 1-140 chars, got {len(text)}"
    # Single sentence: exactly one terminal period, no other sentence
    # terminators anywhere in the line.
    assert text.endswith(".") and text.count(".") == 1, "entry must be a single sentence"
    assert not any(c in text for c in "!?"), "no second sentence allowed"
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
