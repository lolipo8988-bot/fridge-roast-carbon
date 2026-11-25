#!/usr/bin/env python3
"""Midnight Fridge Roast — writes one original one-line roast to /output/entry.txt.

Deterministic: the entry is a fixed string; no randomness, no I/O besides the
single output file, no network, no secrets.
"""

import os

ENTRY = (
    "My fridge locks at midnight like it's guarding state secrets \u2014 "
    "relax, it's leftover pizza, not the nuclear codes."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 200, f"entry length {len(text)} outside 1-200"
    assert text.strip(), "entry must not be only whitespace"
    assert "\n" not in text, "entry must be a single line"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)


if __name__ == "__main__":
    main()
