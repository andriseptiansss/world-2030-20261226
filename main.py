#!/usr/bin/env python3
"""Writes a one-line prediction about daily life in 2030 to /output/entry.txt."""
import os

TEXT = (
    "In 2030 your fridge orders the milk itself, then charges you $2.99 "
    "a month for the premium shelf it keeps it on."
)


def main():
    assert 1 <= len(TEXT) <= 180, len(TEXT)
    out_dir = "/output" if os.path.isdir("/output") else "."
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")
    print("wrote %s (%d chars)" % (path, len(TEXT)))


if __name__ == "__main__":
    main()
