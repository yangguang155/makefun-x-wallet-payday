#!/usr/bin/env python3
"""Entry program: writes the one-line entry to /output/entry.txt."""

import os

ENTRY = (
    "Payday me bought ¥1,299 noise-cancelling headphones to ignore the "
    "rent reminder; day-after me is ¥38.60, a transit card, and "
    "confidence with no backing."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
