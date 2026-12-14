#!/usr/bin/env python3
"""Write one funny line: the alarm clock's excuse, in its own voice."""

import os

LINE = (
    "After 214 snooze-button assaults and being thrown into the wall, "
    "my union called a 7 a.m. strike, so I watched you oversleep "
    "and took notes for HR."
)


def main() -> None:
    text = LINE + "\n"
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
            f.write(text)
    except OSError:
        with open("./entry.txt", "w", encoding="utf-8", newline="\n") as f:
            f.write(text)


if __name__ == "__main__":
    main()
