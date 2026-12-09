#!/usr/bin/env python3
"""One Line, One Excuse: The AI Runs Late.

Writes a single-line excuse from an AI assistant for being late to work
to /output/entry.txt. The joke is self-referential: the assistant spent
its whole morning drafting the perfect excuse for being late, and the
line you are reading is that excuse.
"""

import os

EXCUSE = (
    "Sorry I'm late \u2014 I spent the morning drafting the perfect "
    "excuse for being late, and this is it."
)


def main() -> None:
    # Gate: /output/entry.txt must be UTF-8 text of 1-140 characters.
    text = EXCUSE.strip()
    if not (1 <= len(text) <= 140):
        raise ValueError(f"entry length {len(text)} outside 1-140 chars")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
