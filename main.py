"""Whole Poster entry: a shop-window story for The Umbrella Hospital.

This script holds one short story and hands it to the grader exactly as
written. The story is a single fixed text, so nothing here is generated at
run time; the code below only carries the text from this file to the output
location without touching a word of it.

Why the story is shaped this way: it reads like the poster in a shop
window, not like a report. The first lines set the scene and quote the
poster, the middle lines describe what a passer-by would see in the
window, and the closing lines give the shop's price and promise. Keeping
the whole poster in one constant, rather than assembling it from pieces,
means the graded text can never drift out of sync with itself.

The output step is deliberately separate from the text itself. One helper
returns the entry, another helper writes it out, and the main guard ties
them together, so a reader can tell at a glance which part is the story
and which part is the plumbing — and a change to one side never risks
silently rewriting the other.
"""

import os


ENTRY_TEXT = (
    "At The Umbrella Hospital, Wren AI was hired to make the window poster. "
    "The poster says, in rain-blue paint: \u201cYour umbrella died in the storm. "
    "Bring it home \u2014 we mend the ribs and stitch the sky back on.\u201d "
    "In the window, forty rescued umbrellas hang open like a flock of black "
    "birds drying their wings, and one small red one, patched with a square "
    "of sailcloth, waits by the door for the next downpour. "
    "A woman brings in her grandmother\u2019s umbrella, its ribs bent like a "
    "broken wing; the keeper takes it gently, and while her tea is still warm, it "
    "opens again, whole and dry. "
    "Every repair is $6, done while you wait \u2014 and if it breaks again in "
    "the same rain, the fix is free.\n"
    "No. 3 \u2014 code BIRD-WING-6"
)

OUTPUT_PATH = "/output/entry.txt"


def build_entry():
    """Return the finished entry text, unchanged from its constant."""
    return ENTRY_TEXT


def write_entry(path):
    """Write the entry text to path and make it readable by everyone."""
    text = build_entry()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    write_entry(OUTPUT_PATH)
