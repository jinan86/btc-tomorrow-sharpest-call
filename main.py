#!/usr/bin/env python3
"""Write one BTC call for tomorrow to /output/entry.txt.

Stdlib only, no network. The call is fixed text authored at build time
from the live market picture on 8 Dec 2026: BTC near $48,000 after
rebounding from a ~$40,844 low, with the Fed's December decision due
tomorrow (9 Dec, 19:00 GMT).
"""

import os

ENTRY = (
    "Tomorrow BTC falls back toward $45,000 as the Fed delivers its "
    "expected 25bp hike to 4.00-4.25% and a hawkish 2027 dot plot lifts "
    "real yields, extending last week's $1.8B spot-ETF outflow; the call "
    "is dead if BTC reclaims $50,000."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
