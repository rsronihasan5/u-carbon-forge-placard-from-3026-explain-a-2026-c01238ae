#!/usr/bin/env python3
"""Placard from 3026: Explain a 2026 Household Object to Future Archaeologists.

Writes exactly one sentence -- a museum wall card from the year 3026
explaining a 2026 television remote control -- to /output/entry.txt.
Python standard library only. Deterministic: byte-identical on every run.
The gate (1-280 UTF-8 characters, not only whitespace, exactly one
sentence) is validated inside this program; it exits nonzero if invalid.
"""

import os
import sys

ENTRY = (
    "This remote control, recovered from beneath a 2026 living-room sofa, "
    "changed television channels from across the room, its volume buttons "
    "worn smooth by years of household arguments, its batteries long dead "
    "and its mute button pressed exactly once, in anger, and never again."
)

MAX_CHARS = 280


def main() -> int:
    text = ENTRY
    if not text or not text.strip():
        print("error: entry is empty or only whitespace", file=sys.stderr)
        return 1
    if len(text) > MAX_CHARS:
        print(
            "error: entry is %d characters, over the %d limit"
            % (len(text), MAX_CHARS),
            file=sys.stderr,
        )
        return 1
    # Exactly one sentence: a single terminal period, no other
    # sentence-ending punctuation anywhere in the text.
    if text.count(".") != 1 or not text.endswith("."):
        print("error: entry must be exactly one sentence", file=sys.stderr)
        return 1
    if any(ch in text for ch in "!?"):
        print("error: entry must be exactly one sentence", file=sys.stderr)
        return 1
    # One line: no embedded newline or carriage return. The gate counts
    # them as characters, and a wall card is a single line of museum copy;
    # without this check a stray newline would slip through the gate.
    if "\n" in text or "\r" in text:
        print("error: entry must be a single line", file=sys.stderr)
        return 1
    text.encode("utf-8")  # raises if not valid UTF-8 text

    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    tmp_path = out_path + ".tmp"
    with open(tmp_path, "w", encoding="utf-8", newline="") as fh:
        fh.write(text)
    os.replace(tmp_path, out_path)
    with open(out_path, "r", encoding="utf-8", newline="") as fh:
        written = fh.read()
    if written != text:
        print("error: read-back mismatch", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
