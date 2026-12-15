"""Writes one BTC call (one exact number, one reason) to /output/entry.txt."""

import os

LINE = (
    "BTC $42,850 on Friday Dec 18: a close below the Dec 5 $43,776 low "
    "triggers forced selling into thin year-end books, with no real bid "
    "underneath."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
