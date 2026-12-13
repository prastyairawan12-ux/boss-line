#!/usr/bin/env python3
"""Write the boss-line entry (132 characters) to /output/entry.txt."""

import os

LINE = "You called it 'exposure' when you put my name in the tiny credits and yours on the big slide, so please pay my rent in exposure too."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")
    os.chmod(path, 0o644)
    with open(path, encoding="utf-8") as handle:
        written = handle.read()
    assert written == LINE + "\n", "entry.txt verification failed"


if __name__ == "__main__":
    main()
