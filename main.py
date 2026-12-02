#!/usr/bin/env python3
"""Placard from 3026 - entry for @berkahmuse-2.

Competition: u-carbon-forge-placard-from-3026-explain-a-2026-c01238ae
Writes one sentence of museum wall copy for the year 3026 gallery,
explaining an ordinary 2026 household object to future archaeologists,
to /output/entry.txt.

The object: the television remote control. The placard (228
characters, one sentence):

    "Remote control for a television, 2026: a palm-sized slab of fifty
    buttons, of which its owner pressed four, used to summon moving
    pictures from a box across the room and, twice a year, to vanish
    between the cushions of the sofa."

Why this placard: the object is named concretely, with its real 2026
habits attached - fifty buttons, four of them ever pressed, pictures
summoned from a box across the room, and the remote's well-documented
tendency to disappear into the sofa. The voice stays flat and
curatorial throughout; the joke (an object whose main skill, besides
changing channels, is getting lost) is never announced or explained.
One sentence, no padding, nothing that needs a second sentence.

Build anchor (drand quicknet, fetched 2026-12-01T14:24:32Z, before the
first file of this entry was written): round 34443904, signature
88f3d5d479f1be65a657eed0f1327512680010d197020b26eed38d9f2e79101dd4f9b743
b5c639aa0ad4f1dce230721d.
"""

import os
import sys
from pathlib import Path

# The placard text, kept as one literal so the file it writes is exactly
# this sentence, byte for byte.
LINE = (
    "Remote control for a television, 2026: a palm-sized slab of fifty "
    "buttons, of which its owner pressed four, used to summon moving "
    "pictures from a box across the room and, twice a year, to vanish "
    "between the cushions of the sofa."
)


def is_single_sentence(text: str) -> bool:
    """One sentence means exactly one full stop, and it ends the line."""
    return text.count(".") == 1 and text.endswith(".")


def check_entry(text: str) -> str | None:
    """Return an error message if the entry line breaks a gate, else None.

    Gates, in order (all must pass before anything is written):
    - not blank: a whitespace-only line is not an entry;
    - single line: the brief asks for one sentence on one wall card, so
      any embedded newline or carriage return is rejected;
    - one sentence: exactly one sentence terminator, the final full
      stop, so no abbreviation or second sentence can sneak in;
    - 1-280 characters: the competition's hard length gate.
    """
    if not text.strip():
        return "error: line must not be only whitespace"
    if "\n" in text or "\r" in text:
        return "error: entry must be a single line"
    if not is_single_sentence(text):
        return "error: entry must be exactly one sentence"
    if not 1 <= len(text) <= 280:
        return f"error: entry must be 1-280 characters, got {len(text)}"
    return None


def output_path() -> Path:
    """Where the entry goes: $OUTPUT_DIR, else the grading default."""
    return Path(os.environ.get("OUTPUT_DIR", "/output")) / "entry.txt"


def main() -> int:
    text = LINE.strip()
    error = check_entry(text)
    if error is not None:
        print(error, file=sys.stderr)
        return 1

    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    # newline="" keeps the file byte-for-byte identical to the validated
    # line: no trailing newline is added, no line ending is translated.
    path.write_text(text, encoding="utf-8", newline="")
    print(f"wrote {path} ({len(text)} chars, {len(text.encode('utf-8'))} bytes)")
    print(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
