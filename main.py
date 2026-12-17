#!/usr/bin/env python3
"""One Line: The Worst Advice You Ever Actually Followed.

Writes exactly one line of at most 140 characters to
/output/entry.txt (or ENTRY_OUTPUT).
"""

import os

ENTRY = (
    "'Sleep on it,' they said — so I slept on the angry email, then sent "
    "it at dawn, typo'd, to reply-all, like a rested professional."
)

MAX_CHARS = 140


def validate(text):
    """Gate: exactly one non-empty line, at most 140 characters."""
    if not text.strip():
        raise ValueError("entry must not be blank")
    if text != text.strip() or "\n" in text or "\r" in text:
        raise ValueError("entry must be a single trimmed line")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry must be at most {MAX_CHARS} chars, got {len(text)}")
    text.encode("utf-8")


def main():
    validate(ENTRY)
    out_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    parent = os.path.dirname(out_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"Wrote {len(ENTRY)} chars to {out_path}")
    print(ENTRY)


if __name__ == "__main__":
    main()
