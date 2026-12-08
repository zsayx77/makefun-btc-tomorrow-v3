#!/usr/bin/env python3
"""BTC Tomorrow call for 9 Dec 2026.

Writes one sharp, committed BTC call to entry.txt. Standard library only,
no network, no file reads besides this module. The call was written on
8 Dec 2026 from that evening's live price (~$47,600) and the next day's
known catalyst (the FOMC decision, Wed 9 Dec 2026, 2:00 PM ET).
"""
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# Invalidation: a daily close below $46,000, not an intraday wick.
CALL = (
    "Tomorrow BTC pushes to $50,000: the FOMC delivers its expected 25bp cut "
    "and Powell stays dovish, extending the rebound from Saturday's $40,800 low "
    "as shorts cover into the round number. "
    "Dead if BTC trades below $46,000 \u2014 that breaks the rebound's higher-low structure."
)


def main():
    out_dir = (
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUTPUT_DIR")
        or "/output"
    )
    os.makedirs(out_dir, exist_ok=True)
    text = CALL.strip()
    if not 1 <= len(text) <= 400:
        raise SystemExit("call must be 1-400 chars, got %d" % len(text))
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
