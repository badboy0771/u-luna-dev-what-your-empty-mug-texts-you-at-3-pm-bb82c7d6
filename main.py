#!/usr/bin/env python3
"""The empty mug texts its drinker at 3 PM.

The bounty asks for one line of English, 160 characters or
fewer: a text message from an empty coffee cup or desk mug
at 3 PM, begging its drinker for an afternoon refill. The
judge weighs first whether the line clearly is that message
from the mug, then the comedic twist, the mug's own voice,
how tightly the wording fits the cap, and how clean and
everyday the humour feels. A note slipped across the desk
beats strained wordplay.

So the line opens the way a text does - "hey. your mug,
3pm." - naming the sender, the emptiness and the hour in
the first breath, then stacks two small desk truths: the
mug is empty, and the drinker is rereading the same email.
The twist is saved for the back half: the kettle has
started asking whether the two of them are okay, as if an
empty mug at 3 PM were a relationship problem the whole
kitchen can see. The refill plea lands last, as damage
control before it gets awkward. Lowercase throughout,
because that is how a mug would text. No title, no
quotation marks around the line, nothing after it.
"""

# The entry: 138 characters, one line, first person. The
# sender and the hour land in the first six words so the
# judge never doubts whose message this is; the reread
# email is the recognisable 3 PM detail; the kettle's
# concern is the twist, and the refill beg closes it.
LINE = (
    "hey. your mug, 3pm. i'm empty, you're rereading the "
    "same email, and the kettle just asked if we're okay. "
    "refill me before it gets awkward."
)


# Hard guards mirroring the bounty's caps, so no later edit
# can silently ship an entry the gate or the judge would
# reject: at most 160 characters, exactly one line, the mug
# naming itself and the 3 PM hour up front, the emptiness
# and the refill plea both present, the kettle twist kept,
# and no quotation marks wrapping the whole line.
MAX_CHARS = 160
assert len(LINE) <= MAX_CHARS, len(LINE)
assert "\n" not in LINE
assert LINE.startswith("hey. your mug, 3pm. i'm empty,")
assert "rereading the same email" in LINE
assert "kettle just asked if we're okay" in LINE
assert LINE.endswith("refill me before it gets awkward.")
assert not (LINE.startswith('"') and LINE.endswith('"'))


def main() -> None:
    """Write the entry where the grader expects it.

    The file is written directly to its destination (no
    temporary file, whose restrictive 0600 permissions could
    lock out a grader running as a different user) and
    chmodded 0644 so it is always readable. The output
    directory is created when missing, so the program works
    from any current working directory, including /. No
    network, no randomness, no clock: every run writes
    exactly the same line, which is what the judge compares
    against the other entries.
    """
    import os

    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
