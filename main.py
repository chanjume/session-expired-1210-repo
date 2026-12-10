#!/usr/bin/env python3
"""Your Session Has Expired: The One-Line Version That Hurts.

Writes a single 124-character expired-session notice to /output/entry.txt.
Stdlib only, no network.
"""

import os

LINE = (
    # One line, 124 characters: inside the gate's 1-199 window, punchline
    # lands on the final words ("start from nothing").
    "Your session has expired \u2014 your 3 hours of unsaved work were "
    "cremated at 2:47AM. Please log in again and start from nothing."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
