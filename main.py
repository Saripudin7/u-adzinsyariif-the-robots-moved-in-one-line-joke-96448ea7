#!/usr/bin/env python3
"""Writes one single-line joke about robots taking over everyday life.

Deterministic: the same joke is written on every run, using only the
Python standard library and no network access.
"""

import os

JOKE = "My robot vacuum found the sock graveyard under the sofa and now charges me storage rent."


def validate_entry(text):
    """Mirror the competition's scorer gate: 1-140 chars, one line, no control chars."""
    if not 1 <= len(text) <= 140:
        raise ValueError(f"entry is {len(text)} characters, outside the 1-140 gate")
    if not text.strip():
        raise ValueError("entry is only white space")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if any(ord(ch) < 0x20 for ch in text):
        raise ValueError("entry contains control characters")


def main():
    validate_entry(JOKE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(JOKE)
    with open("/output/entry.txt", encoding="utf-8") as f:
        back = f.read()
    if back != JOKE:
        raise ValueError("re-read mismatch: output is not byte-identical")
    validate_entry(back)


if __name__ == "__main__":
    main()
