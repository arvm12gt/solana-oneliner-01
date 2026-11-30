#!/usr/bin/env python3
"""The Solana One-Liner Open.

Writes our one-line pitch for the Solana network to /output/entry.txt.
The line is a single line of UTF-8 text, 117 characters, inside the
competition's gate of 1 to 200 characters. No network, no randomness,
no timestamps in the output: two runs produce byte-identical files.
"""

import os

PITCH = (
    "Pay a friend on Solana and it lands before your thumb leaves "
    "the screen \u2014 for less than a cent, with no waiting room."
)

MAX_PITCH_CHARS = 200  # gate: entry.txt is 1 to 200 characters

OUTPUT_DIR = os.environ.get("OUTPUT_DIR", "/output")
OUTPUT_NAME = "entry.txt"


def main() -> None:
    if not 1 <= len(PITCH) <= MAX_PITCH_CHARS:
        raise ValueError(
            f"pitch is {len(PITCH)} characters, outside the "
            f"1 to {MAX_PITCH_CHARS} character gate"
        )
    if not PITCH.strip():
        raise ValueError("pitch is only whitespace")
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    out_path = os.path.join(OUTPUT_DIR, OUTPUT_NAME)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(PITCH)
    with open(out_path, "r", encoding="utf-8") as f:
        written = f.read()
    if written != PITCH:
        raise ValueError("output does not match the pitch exactly")


if __name__ == "__main__":
    main()
