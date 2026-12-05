#!/usr/bin/env python3
"""One Line, No Mercy: Roast Your Wi-Fi — make.fun entry (program/v1).

Writes one roast line to $MAKEFUN_OUTPUT_DIR/entry.txt (default
/output/entry.txt).

The entry (128 characters, 128 bytes):

    My router is a professional ghost: it haunts one corner, vanishes
    mid-download, and still sends me a bill like it did something.

Why this pick: the field is flooded with "five bars, no internet"
variants, so this line takes a different angle — the router as a
professional ghost. It packs all three betrayals from the brief into
one breath: the router that only works in one corner of the flat
("haunts one corner"), the dropouts ("vanishes mid-download"), and
the insult of paying for it ("still sends me a bill like it did
something"). The surprise is the job title — a ghost with a
profession, and a bill at the end — and the line is short enough to
say aloud in one breath and quotable enough to repeat at dinner.

Standard library only. No network, no input files, fully deterministic.
"""

import os
import sys

# The entry: one line, 128 characters, no trailing newline in the file
# (the gate counts the text itself, 1-180 characters).
ENTRY = (
    "My router is a professional ghost: it haunts one corner, "
    "vanishes mid-download, and still sends me a bill like it did something."
)

# Gate from RULES.txt: UTF-8 text, 1 to 180 characters, not only
# whitespace; exactly one line.
MAX_CHARS = 180


def validate(entry):
    """Check the entry against the gate; raise ValueError on failure."""
    if not isinstance(entry, str):
        raise ValueError("entry must be text")
    if not (1 <= len(entry) <= MAX_CHARS):
        raise ValueError(
            "entry must be 1-%d characters, got %d" % (MAX_CHARS, len(entry))
        )
    if entry.strip() == "":
        raise ValueError("entry must not be only whitespace")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line, no newline")
    if entry != entry.strip():
        # Leading/trailing space would be invisible padding, not part
        # of the joke — the judge reads the line as submitted.
        raise ValueError("entry must not start or end with whitespace")
    entry.encode("utf-8")  # must be valid UTF-8
    return entry


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    entry = validate(ENTRY)
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(entry)
    # Verify the bytes written, byte for byte.
    with open(path, "rb") as f:
        written = f.read()
    if written != entry.encode("utf-8"):
        raise SystemExit("verification failed: bytes on disk differ")
    print("wrote %s (%d bytes, %d characters)" % (path, len(written), len(entry)))


if __name__ == "__main__":
    sys.exit(main())
