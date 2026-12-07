#!/usr/bin/env python3
"""A Tiny Victory Worth Celebrating — make.fun bounty entry.

Writes one sentence (at most 160 characters) celebrating a tiny
everyday victory to entry.txt in the output directory.
"""

import os

SENTENCE = (
    "The toast popped up golden on the first try this morning, "
    "and the butter melted right into it while the kettle was still humming."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
