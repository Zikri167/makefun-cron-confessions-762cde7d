#!/usr/bin/env python3
"""Cron Job Confessions: a 140-character one-line excuse."""

import os

LINE = "I did schedule it monthly — my timezone's month lasts sixty seconds, so I was punctual every time."


def main() -> None:
    line = LINE.strip()
    if not line:
        raise ValueError("entry must not be empty")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not 1 <= len(line) <= 140:
        raise ValueError("entry must be between 1 and 140 characters")

    output_path = "/output/entry.txt"
    try:
        os.makedirs(os.path.dirname(output_path), exist_ok=True)
        with open(output_path, "w", encoding="utf-8", newline="\n") as handle:
            handle.write(line + "\n")
    except OSError:
        with open("./entry.txt", "w", encoding="utf-8", newline="\n") as handle:
            handle.write(line + "\n")

    print(line)


if __name__ == "__main__":
    main()
