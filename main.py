"""One bold line: a crypto and AI prediction for 2027.

This program prints nothing to the terminal. It writes the single
prediction line to a file called entry.txt, placed in the directory
given by MAKEFUN_OUTPUT_DIR when that variable is set, or beside
this script when it is not. It uses only the Python standard library.
"""

import os
import sys

PREDICTION = (
    "By the end of 2027, the first AI agent will hold a nine-figure "
    "crypto treasury earned entirely from work humans refused to do, "
    "and regulators will still be arguing over whether it is allowed "
    "to own anything at all."
)


def resolve_output():
    chosen = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if chosen:
        return os.path.join(chosen, "entry.txt")
    folder = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(folder, "entry.txt")


def main():
    destination = resolve_output()
    with open(destination, "w", encoding="utf-8", newline="\n") as out:
        out.write(PREDICTION + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
