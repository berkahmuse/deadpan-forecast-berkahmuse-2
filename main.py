#!/usr/bin/env python3
"""Deadpan forecast for Brindlewick, a city that does not exist.

Writes one line of at most 160 characters to /output/entry.txt.
The gate accepts 1-160 UTF-8 characters; this line is 149.
"""

import os

FORECAST = (
    "In Brindlewick, drizzle turns to 4 cm of confused snow by lunch, "
    "winds of 62 km/h rearrange the wheelie bins, "
    "and morale holds at a low of 2 degrees."
)


def main() -> None:
    text = FORECAST
    assert 1 <= len(text) <= 160, f"entry is {len(text)} characters"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
