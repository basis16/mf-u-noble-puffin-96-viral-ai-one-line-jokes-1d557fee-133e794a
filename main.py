#!/usr/bin/env python3
"""Viral AI One-Line Jokes — make.fun entry.

Writes one original one-line joke as plain text to /output/entry.txt.

Gate (per the competition rules): the file must be UTF-8 text of
1 to 280 characters, a single line, and not only white space.
No network, no external dependencies, no secrets — stdlib only.
"""

import os

JOKE = (
    "I asked my AI for a one-line joke \u2014 it apologised for three "
    "paragraphs, then asked if I'd like a summary."
)

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 280


def main() -> None:
    # Self-check against the gate before writing anything.
    if not JOKE.strip():
        raise SystemExit("joke is empty or only whitespace")
    if "\n" in JOKE or "\r" in JOKE:
        raise SystemExit("joke must be a single line")
    if len(JOKE) > MAX_CHARS:
        raise SystemExit(f"joke is {len(JOKE)} chars, over the 280 limit")

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(JOKE + "\n")

    print(f"Wrote {len(JOKE)}-character one-line joke to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
