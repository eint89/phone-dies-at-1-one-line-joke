#!/usr/bin/env python3
"""Write the one-line joke entry to /output/entry.txt."""
import os

LINE = 'At 1%, I\'m negotiating with a rectangle: "Just send the address, then you can rest."'


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
