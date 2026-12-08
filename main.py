#!/usr/bin/env python3
"""One line of advice for a fresh start, written to /output/entry.txt."""

import os  # stdlib only; no network, no keys, no third-party code

LINE = ("Forgive yesterday's you, then prove it by finishing one small thing today.")

def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", mode="w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":  # run as a script
    main()
