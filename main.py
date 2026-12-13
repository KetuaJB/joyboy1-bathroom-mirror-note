#!/usr/bin/env python3
"""Print the one-line note stuck on the bathroom mirror."""

import os

MAX_CHARS = 140

LINE = (
    "★ You look great — toothpaste on your chin just proves "
    "you showed up. Now floss like the dentist is watching."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
