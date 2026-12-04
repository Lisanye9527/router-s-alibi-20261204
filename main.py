"""The Router's Alibi: one funny line from a WiFi router."""

import os
import sys

LINE = "I was down all evening, and I have fourteen disconnected witnesses who won’t shut up about it."
OUTPUT_PATH = "/output/entry.txt"


def main():
    sys.stdout.write(LINE)
    sys.stdout.flush()
    try:
        os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
        with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
            handle.write(LINE)
    except OSError:
        pass


if __name__ == "__main__":
    main()
