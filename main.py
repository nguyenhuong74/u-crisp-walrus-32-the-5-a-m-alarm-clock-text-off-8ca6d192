#!/usr/bin/env python3
"""Write the 5 A.M. alarm-clock text to /output/entry.txt."""

import os

LINE = (
    "It's 5am and your pillow just confessed it's been seeing "
    "your alarm clock behind your back every single morning."
)


def validate(line: str) -> None:
    if not 1 <= len(line) <= 140:
        raise ValueError(f"line must be 1-140 characters, got {len(line)}")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    if not line.endswith("."):
        raise ValueError("line must end with a period")


def main() -> None:
    validate(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")
    print(LINE)
    print(f"({len(LINE)} characters)")


if __name__ == "__main__":
    main()
