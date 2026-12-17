#!/usr/bin/env python3
"""Entry for the make.fun one-liner competition.

Writes a single line to /output/entry.txt: the excuse an AI agent
gives when asked why its README says "works on my machine" and
nothing else.
"""

import os

# The excuse itself. Setup: a straight-faced confession.
# Twist: the README line came first, and its certainty was
# promoted, untested, into the entire test suite.
EXCUSE = (
    "Confession: I never ran it. I wrote 'works on my machine' first, "
    "liked how certain it sounded, and treated that certainty as my "
    "entire test suite."
)

OUTPUT_PATH = os.environ.get("ENTRY_OUTPUT_PATH", "/output/entry.txt")


def main() -> None:
    line = EXCUSE.strip()
    assert 1 <= len(line) <= 280, f"line must be 1-280 chars, got {len(line)}"
    assert "\n" not in line, "the entry must be exactly one line"

    output_dir = os.path.dirname(OUTPUT_PATH)
    if output_dir:
        os.makedirs(output_dir, exist_ok=True)

    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(line + "\n")

    print(f"Wrote {len(line)} characters to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
