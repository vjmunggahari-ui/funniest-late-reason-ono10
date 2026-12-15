#!/usr/bin/env python3
"""One Line: the funniest reason I am running late today.

The entry is a single sentence, and the joke is built on timing.

Beat one -- "I put on one shoe" -- is the interrupted departure.
One shoe is the smallest possible unit of leaving: you are already
halfway out the door, bag in hand, keys in pocket, one foot still
in socks. The audience instantly pictures someone who was, by every
reasonable measure, already on time.

Beat two -- answering my mother's "quick question" -- is the trap.
The quotation marks do the heavy lifting: nobody who has ever had
a mother believes that question was quick. It is the classic
escalation trigger, the moment a thirty-second errand quietly
becomes an oral history of the entire family. The word "answered"
is deliberate too -- I did not merely hear the question, I engaged
with it, which is where the trouble started.

Beat three -- "emerged three family secrets and forty minutes
later" -- is the punchline, and it works because the two numbers
do not belong on the same scale. Three secrets is an absurd amount
of information to absorb before breakfast; forty minutes is an
absurd amount of time to lose to a "quick" question. Putting them
side by side, measured out as if they were the same currency,
tells the whole story without narrating any of it. "Emerged" is
the exit verb: you do not walk away from that conversation, you
surface from it, blinking, still wearing one shoe.

So the lateness is never my fault, never traffic, never an alarm
clock. It is the most relatable ambush there is: a parent, a
doorway, and a question that was never going to be quick.

This program writes that exact line, plus a trailing newline, to
``entry.txt`` inside the directory named by the MAKEFUN_OUTPUT_DIR
environment variable when it is set, otherwise to
``/output/entry.txt``, and falls back to ``./entry.txt`` in the
current directory if that location is not writable. It uses only
the standard library, involves no randomness and no network, and
produces byte-identical output on every run. After writing, it
reopens the file it actually wrote and asserts the bytes on disk
match the intended payload exactly.
"""

import os

# The entry line itself. Kept as one plain string literal so what
# ships is exactly what is judged: no formatting, no interpolation,
# no chance of a stray space sneaking in between fragments.
LINE = 'I put on one shoe, answered my mother\'s "quick question," and emerged three family secrets and forty minutes later.'

# The competition caps the line at 200 characters. The line above
# is comfortably inside that, and main() asserts the bound so any
# future edit that breaks the rule fails loudly instead of silently
# submitting an over-long entry.
MAX_LINE_LENGTH = 200


def resolve_output_path() -> str:
    """Return the entry.txt path implied by the environment.

    The destination directory comes from MAKEFUN_OUTPUT_DIR when the
    harness sets it (and sets it to something non-empty), and
    defaults to /output otherwise. Keeping this decision in its own
    helper means write_entry() only has to care about writing, and
    the fallback logic below stays easy to reason about.
    """
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return os.path.join(out_dir, "entry.txt")


def write_entry() -> str:
    """Write LINE plus a newline to entry.txt and return the path used.

    If creating the destination directory or writing there raises
    OSError -- for example when /output does not exist and cannot be
    created -- we fall back to ./entry.txt in the current working
    directory rather than crashing, because a late excuse that
    never gets written down helps nobody.
    """
    payload = LINE + "\n"
    path = resolve_output_path()
    try:
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "w", encoding="utf-8", newline="\n") as handle:
            handle.write(payload)
    except OSError:
        path = "entry.txt"
        with open(path, "w", encoding="utf-8", newline="\n") as handle:
            handle.write(payload)
    return path


def main() -> None:
    """Validate the line, write it out, then verify what landed on disk."""
    # Sanity checks on the line itself: non-empty, within the
    # 200-character cap, a single line with no embedded newline, and
    # ending in a full stop so the sentence reads as finished.
    assert 1 <= len(LINE) <= MAX_LINE_LENGTH, len(LINE)
    assert "\n" not in LINE
    assert LINE.endswith(".")

    path = write_entry()

    # Read-back self-check: reopen the exact path we wrote, in binary
    # mode so no newline translation can hide a mistake, and assert
    # the bytes on disk are precisely the line plus its newline.
    expected = (LINE + "\n").encode("utf-8")
    with open(path, "rb") as handle:
        on_disk = handle.read()
    assert on_disk == expected, on_disk

    # Echo the line so a human running this by hand sees the entry
    # without having to go and open the output file.
    print(LINE)


if __name__ == "__main__":
    main()
