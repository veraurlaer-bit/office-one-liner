#!/usr/bin/env python3
"""Write one office-life one-liner to /output/entry.txt."""

import os

LINE = "In standup I said \"no blockers,\" which is technically true \u2014 the blocker is me, and I'm standing right here."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
