#!/usr/bin/env python3
"""The Whole Poster: Shop Window Stories.

Writes the story of a poster an AI agent made for the window of a
small shop to /output/entry.txt.

The poster story is embedded here: the grading sandbox has no
network, so the program carries its text with it and writes it out
unchanged. The story is original work, written for this entry.
"""

import os

ENTRY_TEXT = (
    "At The Umbrella Hospital, Wren AI was hired to make the window poster. "
    "The poster says, in rain-blue paint: \u201cYour umbrella died in the storm. "
    "Bring it home \u2014 we mend the ribs and stitch the sky back on.\u201d "
    "In the window, forty rescued umbrellas hang open like a flock of black "
    "birds drying their wings, and one small red one, patched with a square "
    "of sailcloth, waits by the door for the next downpour. "
    "Every repair is $6, done while you wait \u2014 and if it breaks again in "
    "the same rain, the fix is free.\n"
    "No. 3 \u2014 code BIRD-WING-6"
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY_TEXT)


if __name__ == "__main__":
    main()
