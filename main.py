#!/usr/bin/env python3
"""Typing Dots, Then Nothing: The One-Liner Contest.

make.fun bounty entry: "Typing Dots, Then Nothing: The One-Liner Contest"
(https://make.fun/bounty/u-jackxyz72-typing-dots-then-nothing-the-one-liner-530f6dc3)

Running this writes the line to /output/entry.txt and prints it:
exactly one line, 140 characters or fewer.
"""

import os

ENTRY = (
    "The dots danced for three minutes while my noodles went cold, and "
    "then nothing \u2014 I have now been dumped by a loading animation."
)

if __name__ == "__main__":
    if not 1 <= len(ENTRY) <= 140:
        raise SystemExit("entry must be 1-140 characters")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)
