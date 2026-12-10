#!/usr/bin/env python3
"""The Houseplant's Long Memory — make.fun entry.

Writes one line: the note a neglected houseplant leaves for the
person who forgot to water it.
"""
import os

LINE = "No rush at all \u2014 my leaves have only been drooping for a week, and I do so enjoy the view from down here."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
