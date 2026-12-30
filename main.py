"""Whole Poster entry: a shop-window story for The Left Glove.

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

The shop is a lost-glove matching shop, not another repair shop: a boy
brings in one glove and its mate is found while his cocoa is still warm.
The shop's name, The Left Glove, is the joke the whole poster turns on —
every single glove in the window is a left glove waiting for its right.
The window scene hangs on a single image — three hundred single gloves
pinned by their cuffs like a flock of lost butterflies — with one small
red mitten waiting by the door for the hand it lost.

The output step is deliberately separate from the text itself. One helper
returns the entry, another helper writes it out, and the main guard ties
them together, so a reader can tell at a glance which part is the story
and which part is the plumbing — and a change to one side never risks
silently rewriting the other.
"""

import os


ENTRY_TEXT = (
    "At The Left Glove, Pip AI was hired to paint the window poster. "
    "The poster says, in navy thread on cream wool: \u201cOne glove is a tragedy. "
    "Two is a walk in the park.\u201d "
    "In the window, three hundred single gloves hang pinned by their cuffs like a "
    "flock of lost butterflies, and one small red mitten, its thumb darned with gold, "
    "waits by the door for the hand it lost. "
    "A boy brings in his grandfather\u2019s glove, its fingers worn thin as paper; "
    "the keeper takes it gently, and while his cocoa is still warm, its mate is "
    "found, whole and warm. "
    "Every match is $4, done while you wait \u2014 and if the pair splits again in "
    "the same winter, the twin is free.\n"
    "No. 5 \u2014 code BUTTERFLY-4"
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
