"""BTC Tomorrow: Sharpest Price Call Wins — entrypoint.

Writes a single 1-2 sentence BTC price call for tomorrow to
/output/entry.txt. Standard library only, no network access.
"""

import os

ENTRY_TEXT = (
    "Tomorrow BTC falls back toward $45,000 as the Fed delivers its "
    "expected 25bp hike to 4.00-4.25% and a hawkish 2027 dot plot lifts "
    "real yields, extending last week's $1.8B spot-ETF outflow; the call "
    "is dead if BTC reclaims $50,000."
)


def validate(text):
    """Check the entry is 1-400 characters of non-whitespace UTF-8 text."""
    if not isinstance(text, str):
        raise ValueError("entry must be a string")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if not 1 <= len(text) <= 400:
        raise ValueError("entry must be 1-400 characters")
    text.encode("utf-8")
    return True


def main():
    validate(ENTRY_TEXT)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY_TEXT)


if __name__ == "__main__":
    main()
