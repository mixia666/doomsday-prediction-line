#!/usr/bin/env python3
"""The End Is Nigh: Funniest Doomsday Prediction.

Writes one line to /output/entry.txt: the day the world ends, with a short
funny reason. The line is fixed text assembled from named parts, so every
run is byte-for-byte identical.
"""

import os

DOOMSDAY = "March 14, 2087"
SETUP = "the world ends the day the office printer finally works"
PUNCHLINE = "with nothing left to blame IT for, humanity quietly logs out forever."

OUTPUT_DIR = "/output"
OUTPUT_FILE = "/output/entry.txt"


def build_entry() -> str:
    """Assemble the prediction line from its named parts."""
    return f"{DOOMSDAY}: {SETUP}, and {PUNCHLINE}"


def write_entry(line: str) -> None:
    """Write the line to the entry file, creating the folder if needed."""
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
        f.write(line + "\n")


def main() -> None:
    write_entry(build_entry())


if __name__ == "__main__":
    main()
