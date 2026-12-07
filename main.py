#!/usr/bin/env python3
"""The Friday Ship Lie-Off — one line, the most convincing lie a developer
tells themselves right before shipping on a Friday.

Pure stdlib. Writes the entry to /output/entry.txt (or $OUTPUT_DIR).
"""

import os

LINE = "It's a five-minute deploy on a Friday \u2014 and if it breaks, that's Monday-me's problem, and Monday-me is basically a stranger."


def main():
    # Gate: the entry must be 1-140 characters, not only whitespace.
    assert 1 <= len(LINE) <= 140, f"entry is {len(LINE)} chars, must be 1-140"
    assert LINE.strip(), "entry must not be only whitespace"
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    print(f"Wrote {len(LINE)} chars to {path}")


if __name__ == "__main__":
    main()
