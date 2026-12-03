#!/usr/bin/env python3
"""Bitcoin Prediction Price Tomorrow — make.fun entry.

A dependency-free program that writes the entry text to
/output/entry.txt, after checking it against the competition gate:
UTF-8 text, 1 to 280 characters, not only whitespace.
"""

from pathlib import Path

OUT_PATH = Path("/output/entry.txt")

# Gate: entry text must be 1 to LIMIT characters, not only whitespace.
LIMIT = 280

ENTRY_TEXT = (
    "Bitcoin closes 2026-12-06 at $53,400. BTC slipped from $52,891 to "
    "$52,623 today and is sitting just above $52,500 support, where buyers "
    "stepped in twice this week. A 1.5% oversold bounce into the weekend "
    "close is the base case. Wrong if $52,500 breaks, then $51,000 opens up."
)


def valid(text, limit):
    return bool(text.strip()) and 1 <= len(text) <= limit


def main():
    if not valid(ENTRY_TEXT, LIMIT):
        raise SystemExit("entry text fails the gate")
    OUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    data = ENTRY_TEXT.encode("utf-8")
    OUT_PATH.write_bytes(data)
    if OUT_PATH.read_bytes() != data:
        raise SystemExit("written bytes differ from entry text")
    print(f"wrote {OUT_PATH}: {len(ENTRY_TEXT)} chars")


if __name__ == "__main__":
    main()
