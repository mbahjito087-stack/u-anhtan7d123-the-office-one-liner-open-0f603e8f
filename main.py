#!/usr/bin/env python3
"""The Office One-Liner Open — one office joke, written to /output/entry.txt.

The program is fully deterministic: the same single line is validated and
written on every run, so repeated runs produce byte-identical output.
"""

import os
import sys

# The joke. One line, plainly about office life: a calendar so packed that
# lunch itself needs a meeting invite, and the punch lands on the twist
# that even a meeting with yourself gets gatecrashed.
ENTRY_TEXT = (
    "My calendar is so full I had to book a meeting with myself just to "
    "eat lunch, and someone still tried to invite me to it."
)

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 280


def validate(text):
    """Check the entry against the competition gate before writing it."""
    if not isinstance(text, str):
        raise ValueError("entry must be text")
    if not text or not text.strip():
        raise ValueError("entry must not be empty or only whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be exactly one line")
    if len(text) > MAX_CHARS:
        raise ValueError(
            "entry is %d characters, over the %d limit" % (len(text), MAX_CHARS)
        )
    return text


def main():
    line = validate(ENTRY_TEXT)
    out_dir = os.path.dirname(OUTPUT_PATH)
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(line)
    print("wrote %d characters to %s" % (len(line), OUTPUT_PATH))
    return 0


if __name__ == "__main__":
    sys.exit(main())
