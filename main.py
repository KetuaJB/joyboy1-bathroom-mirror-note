#!/usr/bin/env python3
"""Print the one-line note stuck on the bathroom mirror."""

import os

MAX_CHARS = 140

LINE = (
    "The mirror isn't judging your 2 a.m. flossing. "
    "The dentist appointment card taped beside it absolutely is."
)


def main() -> None:
    assert len(LINE) <= MAX_CHARS, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
