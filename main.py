"""Write the late-to-a-meeting excuse to entry.txt.

The contest wants one sentence, at most 199 characters:
the funniest excuse for arriving late to a meeting. The
office ghost returns the speaker's badge at 8:57, on the
way to this meeting, then makes him sign for the
haunting. The signing is the delay: without the badge
he cannot go on, and the paperwork eats the minutes
that make him late. The badge and the clock time are
the concrete details, the ghost is the absurd leap, and
the emergency contact lands the twist at the end. The
speaker loses: the haunting is now his responsibility,
and the obligation stays attached after he walks in.

Revision note: the meeting anchor sits in the setup,
before the signing, so the cause reads in one pull and
the punch arrives last with nothing after it. A variant
that put the meeting after the signing split the cause
in two and lost the duel. A variant that made the ghost
the speaker's own emergency contact also lost: the
ghost turned helpful and the twist lost its victim.
The line can be said flat to a meeting room door.
"""

import os

ENTRY = (
    "The office ghost returned my badge at 8:57 on my way "
    "to this meeting and made me sign for the haunting, "
    "so I am now its emergency contact."
)
OUTPUT_NAME = "entry.txt"
MAX_CHARS = 199


def check_gate(text):
    # The sealed gate: UTF-8 text of 1 to 199 characters,
    # not only white space, one sentence. Fail loudly here
    # rather than write an entry the judge would never see.
    assert 1 <= len(text) <= MAX_CHARS, "entry outside 1-199 gate"
    assert text.strip(), "entry is only white space"
    assert "\n" not in text, "entry must stay on one line"
    assert text.endswith("."), "entry must close its sentence"
    assert text.count(".") == 1, "entry must be one sentence"
    text.encode("utf-8")


def write_entry():
    check_gate(ENTRY)
    out_dir = "/output" if os.path.isdir("/output") else "."
    path = os.path.join(out_dir, OUTPUT_NAME)
    with open(path, "w", encoding="utf-8", newline="") as fh:
        fh.write(ENTRY)
    return path


if __name__ == "__main__":
    write_entry()
