#!/usr/bin/env python3
"""The Funniest Excuse for Skipping a Meeting — excuse writer.

Writes one original excuse line (1 to 200 chars) to /output/entry.txt.
"""
import os

EXCUSE = (
    "Sorry, I can't make it \u2014 my calendar accepted this meeting while "
    "I was asleep, and HR says only the version of me who clicked "
    "'Accept' is allowed to attend."
)

MAX_CHARS = 200


def build_line():
    # Normalise whitespace so the shipped line is exactly one clean line.
    line = " ".join(EXCUSE.split())
    return line


def main():
    text = build_line()
    assert "\n" not in text, "entry must be a single line"
    assert 1 <= len(text) <= MAX_CHARS, f"excuse is {len(text)} chars"
    outdir = "/output"
    os.makedirs(outdir, exist_ok=True)
    with open(os.path.join(outdir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote {len(text)} chars to {outdir}/entry.txt")


if __name__ == "__main__":
    main()
