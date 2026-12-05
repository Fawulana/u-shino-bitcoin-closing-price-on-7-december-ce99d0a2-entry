#!/usr/bin/env python3
"""Bitcoin closing-price call for 7 December 2026 (Binance BTC/USDT).

Writes one exact price call plus one sentence of reasoning to
/output/entry.txt. Deterministic, offline, standard library only.
"""

from pathlib import Path

# The call, grounded in live market data checked 6 Dec 2026:
# BTC fell from ~$59,000 (2 Dec close) to ~$43,300 after breaking the
# $49,500 head-and-shoulders neckline on $2B+ liquidations and the largest
# capitulation day on record (Glassnode: $4B realised losses); $41,500 is
# the next major downside support flagged after the breakdown, just below
# the 4 Dec low of $42,000, so the close lands on that level.
ENTRY_TEXT = (
    "$41,500 \u2014 Bitcoin broke its head-and-shoulders neckline on "
    "$2 billion of liquidations and capitulation selling is driving it "
    "to the next major downside support."
)

OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    text = ENTRY_TEXT
    assert 1 <= len(text) <= 240, f"entry length {len(text)} outside 1-240"
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
