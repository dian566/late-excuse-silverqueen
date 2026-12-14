#!/usr/bin/env python3
"""The Funniest One-Line Excuse for Being Late.

Writes one line to /output/entry.txt (program/v1 harness): the single
excuse a real person would actually send when running behind. The gate
accepts UTF-8 text of 1 to 140 characters, not only whitespace.

The line: everybody has waved back at someone who was not waving at
them. The shame is instant, universal, and completely believable --
and taking the longer route to avoid walking past that stranger again
is exactly the kind of small, honest detour that makes a person late
for a reason no manager has heard before. It is self-deprecating
without grovelling, warm rather than mean, and it lands on the first
read with nothing to unpack.
"""

import os

ENTRY = (
    "Sorry I'm late \u2014 I waved back at a stranger who wasn't waving "
    "at me, so I had to take a longer route out of pure shame."
)
MAX_LEN = 140


def validate(entry):
    """Hold the line to the gate: UTF-8, 1-140 characters, one line.

    A line break anywhere would turn the excuse into a paragraph, and
    leading or trailing whitespace would pad it, so both are rejected.
    The excuse must also open as an apology, because that is what a
    person running behind actually sends first.
    """
    if not isinstance(entry, str):
        raise TypeError("entry must be a string")
    entry.encode("utf-8")  # raises UnicodeEncodeError on bad content
    if not entry.strip():
        raise ValueError("entry must not be only whitespace")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line, no line breaks")
    if entry != entry.strip():
        raise ValueError("entry must not start or end with whitespace")
    if not 1 <= len(entry) <= MAX_LEN:
        raise ValueError(
            f"entry must be 1-{MAX_LEN} characters, got {len(entry)}"
        )
    if not entry.lower().startswith("sorry"):
        raise ValueError("an excuse for being late opens with sorry")
    return entry


def main():
    entry = validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(entry)


if __name__ == "__main__":
    main()
