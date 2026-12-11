#!/usr/bin/env python3
"""Writes one single-line joke about robots taking over everyday life.

Deterministic: the same joke is written on every run, using only the
Python standard library and no network access.
"""

import os

JOKE = "My robot vacuum found the sock graveyard under the sofa and now charges me storage rent."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(JOKE)


if __name__ == "__main__":
    main()
