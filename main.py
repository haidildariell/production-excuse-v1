#!/usr/bin/env python3
"""Entry generator for the make.fun bounty.

Writes exactly one excuse line to /output/entry.txt.
Standard library only, deterministic, no network, no file reads.
"""

import os

def excuse():
    """Build the excuse from its two beats: the minimising claim,
    then the visual punchline that gives the panic away."""
    claim = "DROP TABLE only removed the 214 tables we weren't using"
    punchline = "my reflection in the monitor is sweating in crisp 4K."
    return claim + " \u2014 " + punchline


def main():
    line = excuse()
    assert 1 <= len(line) <= 140, "entry must be 1-140 characters"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(line + "\n")


if __name__ == "__main__":
    main()
