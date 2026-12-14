"""Writes one BTC call (one exact number, one reason) to /output/entry.txt."""

import os

LINE = (
    "$43,850 next Friday: BTC just lost $46,500 on thin year-end liquidity "
    "while the $50,957 realized price caps every bounce, so forced sellers, "
    "not ETF dip-buyers, set the marginal price."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
