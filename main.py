"""Your Wallet's One-Line Yelp Review of Your Spending.

A tired wallet, kept for emergencies, rates its owner in one line.
Writes the review to entry.txt in the output directory and prints it.
"""

import os

LINE = (
    "★☆☆☆☆ Kept for emergencies for 6 years; emergencies were a $34 candle, "
    "$18 delivery, and sneakers. I am now the emergency."
)


def main():
    # Gate: UTF-8 single line, 1-199 characters.
    assert "\n" not in LINE and "\r" not in LINE
    assert 1 <= len(LINE) <= 199
    out_dir = (
        os.environ.get("ENTRY_OUT")
        or os.environ.get("MAKEFUN_OUTPUT_DIR")
        or "/output"
    )
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
