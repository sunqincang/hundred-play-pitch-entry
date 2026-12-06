#!/usr/bin/env python3
"""The Hundred-Play Pitch Jam — entry program.

Writes a four-line original game pitch to the output file.
The output path is $MAKEFUN_OUTPUT_DIR/entry.txt when set,
$OUTPUT_DIR/entry.txt when set, otherwise /output/entry.txt.
Lines: Name, Hook, Core loop, Why replay. At most 120 words.
"""

import os

LINES = [
    "Tidekeeper's Last Hundred Days",
    "You are the last keeper of a lighthouse that burns memories for light, and every night the tide steals one more of yours.",
    "In your first 30 seconds you light the lamp, choose which memory to burn, and sweep the beam to guide one ship home before the tide comes in.",
    "Every run burns a different memory, so the map, the ships, and the keeper's own past rearrange \u2014 no two lighthouses ever remember the same sea.",
]

TEXT = "\n".join(LINES)


def validate_text(text):
    lines = text.split("\n")
    if len(lines) != 4:
        raise ValueError("Entry must be exactly four lines, got %d." % len(lines))
    if any(not line.strip() for line in lines):
        raise ValueError("Entry lines must not be blank.")
    words = text.split()
    if len(words) > 120:
        raise ValueError("Entry is %d words, over the 120-word limit." % len(words))
    if len(text) > 800:
        raise ValueError(
            "Entry is %d characters, over the 800-character limit." % len(text)
        )


def main():
    validate_text(TEXT)
    out_dir = (
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUTPUT_DIR")
        or "/output"
    )
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT)
    print("Wrote entry to %s" % path)


if __name__ == "__main__":
    main()
