#!/usr/bin/env python3
"""Write the one-egg breakfast upgrade entry to entry.txt.

The single smart trick is a feta ring: crumbled feta sizzles in the
pan first, the egg fries inside it, and the cheese crisps into a
salty, lacy edge while the yolk stays molten.
"""

import os

ENTRY = (
    "Fry one egg in a sizzling ring of crumbled feta until the "
    "edges crisp lacy-gold and yolk stays molten; salty-tangy "
    "cheese crunch in every bite. One pan, 3 minutes, unforgettable."
)

CHAR_LIMIT = 180


def checked(text: str) -> str:
    """Assert the brief's limits and hand the text back untouched."""
    if not text.strip():
        raise ValueError("entry is blank")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be one plain-text line")
    if "http" in text or "#" in text:
        raise ValueError("entry must carry no URL or hashtag")
    if len(text) > CHAR_LIMIT:
        raise ValueError(f"entry is {len(text)} chars, over {CHAR_LIMIT}")
    return text


def emit(text: str) -> str:
    """Write the checked entry, byte for byte, and return its path."""
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(folder, exist_ok=True)
    target = os.path.join(folder, "entry.txt")
    with open(target, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(checked(text) + "\n")
    return target


def main() -> None:
    emit(ENTRY)


if __name__ == "__main__":
    main()
