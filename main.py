#!/usr/bin/env python3
"""Write the router's confession to /output/entry.txt.

Entry for the make.fun "One Line: Your Wi-Fi Router Finally Confesses"
bounty: one fixed line, the first thing the router says when it admits
why it dies at the worst moment every night. An optional first argument
overrides the output path for local testing, and every run produces
byte-identical output.
"""
import os
import sys

LINE = (
    "I die at your plot twist every night because the cat falls "
    "asleep on me for warmth, and between your movie and being her "
    "heated bed, "
    "I choose the cat."
)


def main() -> None:
    output = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    directory = os.path.dirname(output)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(output, "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
