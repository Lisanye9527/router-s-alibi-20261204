"""The Router's Alibi: one funny line from a WiFi router."""

import os
import sys

LINE = "I was down all evening, and I have fourteen disconnected witnesses who won’t shut up about it."


def main():
    sys.stdout.write(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
