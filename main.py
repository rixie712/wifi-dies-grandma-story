"""Wi-Fi backup plan entry, first draft after team review.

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
    assert "\n" not in LINE and len(LINE) <= 200, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
