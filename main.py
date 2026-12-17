#!/usr/bin/env python3
"""Write a pillow's one-line alibi for making its owner late.

The defence is built as three escalating beats in one arc, and the
pillow is the culprit speaking for itself, not a narrator describing
it. First the denial that is really a confession: the pillow did not
kill the alarm, it adopted it, which flips the expected excuse (the
alarm never rang, the owner snoozed) into the pillow keeping the
alarm on purpose. Then the mechanism only a pillow has: the phone
buzzes 214 times trapped under the pillow's zipper, a hyper-specific
count that also measures exactly how long the owner stayed asleep.
Finally the selfish motive lands on the last word: all that buzzing
was, for the pillow, the best massage it has had in years. The owner
was not late despite the pillow; the owner was late because the
pillow was enjoying itself, and it is not even sorry.

Before writing anything, the program checks the brief's limits by
itself: a single line of English, at most 160 characters, ending as
one finished sentence, with the adoption, the zipper and the massage
all present. If any check fails, it refuses to write and exits
nonzero instead of emitting a bad entry.
"""

import os
import sys

ALIBI = (
    "I didn't kill your 6:59 alarm, I adopted it: 214 buzzes under "
    "my zipper later, that's the best massage I've had in years."
)

CHAR_LIMIT = 160


def problems_with(text):
    """List every way the alibi breaks the brief; empty means fit."""
    found = []
    if not text.strip():
        found.append("the alibi is empty")
    if len(text) > CHAR_LIMIT:
        found.append("more than %d characters" % CHAR_LIMIT)
    if "\n" in text or "\r" in text or "\t" in text:
        found.append("the alibi is not a single line")
    if not text.endswith("."):
        found.append("the alibi does not end as a sentence")
    if "adopted it" not in text:
        found.append("the pillow never confesses to adopting the alarm")
    if "zipper" not in text:
        found.append("the pillow-specific mechanism is missing")
    if "214 buzzes" not in text:
        found.append("the hyper-specific buzz count is missing")
    if not text.endswith("years."):
        found.append("the selfish final sting is missing")
    if text != text.strip() or "  " in text:
        found.append("stray spacing in the alibi")
    if not text.startswith("I "):
        found.append("the pillow is not speaking for itself")
    if any(ord(ch) > 127 for ch in text):
        found.append("the alibi is not plain English ASCII")
    return found


def where_to_write():
    """The file the grader reads, honoring the output-dir override."""
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(folder, "entry.txt")


def main():
    faults = problems_with(ALIBI)
    if faults:
        for fault in faults:
            print("refusing to write: " + fault, file=sys.stderr)
        return 1
    destination = where_to_write()
    parent = os.path.dirname(destination)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(destination, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ALIBI + "\n")
    print(ALIBI)
    return 0


if __name__ == "__main__":
    sys.exit(main())
