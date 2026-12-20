"""Wi-Fi backup plan entry, revised after team review.

Restarting the router was the cliche both reviewers rejected, so
the backup plan became candlelight, cards, and the story Grandma
never gets to finish while the router is alive.
"""

import os

LINE = (
    "When the Wi-Fi dies, we light a candle, deal the cards, and let "
    "Grandma finally finish the story the router has been interrupting "
    "for years."
)


def main() -> None:
    line = LINE.strip()
    assert line == LINE and "\n" not in line and "  " not in line
    assert len(line) <= 200, len(line)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(line + "\n")


if __name__ == "__main__":
    main()
