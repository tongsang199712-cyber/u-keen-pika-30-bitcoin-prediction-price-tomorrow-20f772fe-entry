# Bitcoin Prediction Price Tomorrow
# main.py — make.fun entry for "Bitcoin Prediction Price Tomorrow"
# (competition slug: u-keen-pika-30-bitcoin-prediction-price-tomorrow-20f772fe)
#
# What this program does
# ----------------------
# It writes exactly one text entry to /output/entry.txt and nothing else.
# The competition is a program/v1 bounty: the grader runs this file, then
# a sealed gate scorer checks the artifact, and only a valid artifact
# goes before the head-to-head judge.
#
# The gate (from RULES.txt / competition.yaml)
# --------------------------------------------
#   * /output/entry.txt is UTF-8 text
#   * its length is between 1 and 280 characters (inclusive)
#   * it is not only whitespace
#
# Design notes
# ------------
#   * No dependencies: only Python's standard library is used.
#   * The entry lives in a single constant, ENTRY_LINE, so the text
#     the judge reads is exactly the text written below — no
#     templating, no randomness, no environment lookups, no network
#     access.
#   * Every gate rule gets its own small validation function, and each
#     one is run before anything touches the disk.
#   * The file is written with NO trailing newline, so the byte count
#     of the artifact is exactly the entry itself.
#   * After writing, the program re-reads the file and verifies it
#     byte-for-byte against the constant; any mismatch raises, so a
#     bad artifact can never slip through silently.

# ---------------------------------------------------------------------------
# The entry text
# ---------------------------------------------------------------------------

ENTRY_LINE = (
    "Bitcoin closes 2026-12-06 at $53,400. BTC slipped from $52,891 to "
    "$52,623 today and is sitting just above $52,500 support, where buyers "
    "stepped in twice this week. A 1.5% oversold bounce into the weekend "
    "close is the base case. Wrong if $52,500 breaks, then $51,000 opens up."
)

MAX_CHARS = 280


def check_not_empty(text: str) -> None:
    if len(text) == 0:
        raise ValueError("gate: entry text is empty")


def check_within_limit(text: str) -> None:
    count = len(text)
    if count > MAX_CHARS:
        raise ValueError(
            f"gate: entry text is {count} characters, over the {MAX_CHARS} limit"
        )


def check_not_only_whitespace(text: str) -> None:
    if text.strip() == "":
        raise ValueError("gate: entry text is only whitespace")


def check_single_line(text: str) -> None:
    if "\n" in text or "\r" in text:
        raise ValueError("shape: entry text must be a single line")


def validate_entry(text: str) -> None:
    check_not_empty(text)
    check_within_limit(text)
    check_not_only_whitespace(text)
    check_single_line(text)


OUTPUT_DIR = "/output"
OUTPUT_PATH = "/output/entry.txt"


def write_entry(text: str) -> None:
    import os

    os.makedirs(OUTPUT_DIR, exist_ok=True)
    # No trailing newline is appended: the file holds exactly the text.
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(text)


def verify_entry(text: str) -> None:
    with open(OUTPUT_PATH, "rb") as f:
        on_disk = f.read()
    expected = text.encode("utf-8")
    if on_disk != expected:
        raise ValueError(
            f"verify: /output/entry.txt ({len(on_disk)} bytes) does not match "
            f"the entry text ({len(expected)} bytes)"
        )
    validate_entry(on_disk.decode("utf-8"))


def main() -> None:
    validate_entry(ENTRY_LINE)
    write_entry(ENTRY_LINE)
    verify_entry(ENTRY_LINE)
    print(
        f"wrote {OUTPUT_PATH}: {len(ENTRY_LINE)} chars, "
        f"{len(ENTRY_LINE.encode('utf-8'))} bytes"
    )


if __name__ == "__main__":
    main()
