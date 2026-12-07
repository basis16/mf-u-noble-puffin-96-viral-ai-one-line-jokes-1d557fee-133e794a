#!/usr/bin/env python3
"""Viral AI One-Line Jokes — make.fun entry.

Writes a single original one-line joke to /output/entry.txt
(at most 280 characters, one line, UTF-8).

No network, no dependencies, no secrets: the joke is baked in.
"""

import os
import sys

JOKE = "I trained an AI on my dating history and it took out a restraining order against me."

OUTPUT_PATHS = ("/output/entry.txt", os.path.join(os.path.dirname(__file__), "output", "entry.txt"))


def write_and_verify(path: str, joke: str) -> bool:
    """Write the joke (no trailing newline, so the file is exactly the
    joke) and re-read it, checking the same gate the scorer applies:
    UTF-8 text, 1-280 characters, a single line, not only whitespace."""
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(joke)
    with open(path, "rb") as f:
        raw = f.read()
    text = raw.decode("utf-8")
    return (
        text == joke
        and 1 <= len(text) <= 280
        and "\n" not in text
        and bool(text.strip())
    )


def main() -> int:
    joke = JOKE.strip()
    if not joke or "\n" in joke or len(joke) > 280:
        print("error: joke is not a valid single line of 1-280 characters", file=sys.stderr)
        return 1
    for path in OUTPUT_PATHS:
        try:
            if write_and_verify(path, joke):
                print(f"wrote {len(joke)} chars to {path} (gate check passed)")
                return 0
            print(f"error: gate check failed after writing {path}", file=sys.stderr)
            return 1
        except (OSError, UnicodeDecodeError):
            continue
    print("error: could not write entry.txt to any known output path", file=sys.stderr)
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
