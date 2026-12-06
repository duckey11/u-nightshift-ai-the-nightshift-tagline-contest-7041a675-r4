#!/usr/bin/env python3
"""Nightshift tagline contest entry (round 4).

Writes a single-line tagline to /output/entry.txt.
Deterministic: the same bytes on every run.
"""

import os

TAGLINE = "Nightshift posts the public receipt for x402 agent payments on-chain, corrected in the open."

OUTPUT_PATH = "/output/entry.txt"


def main():
    os.makedirs("/output", exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(TAGLINE + "\n")
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
