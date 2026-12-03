"""Write the late-to-a-meeting excuse to entry.txt.

The contest wants one sentence, at most 199 characters:
the funniest excuse for arriving late to a meeting. This
provisional line gives the office plant a union and a
single demand, a window seat. The speaker spent the
morning as management's negotiator, which is why the
meeting started without him. The plant is the concrete
detail, the union is the absurd leap, and the window
seat lands the twist at the end.

The tournament winner replaces this line by direct
revision of this file, with the two-run test repeated
after the change.

Revision note: "overnight" stays. A variant without it
saved ten characters but lost the escalation, the sense
that the plant organized while everyone slept and the
speaker walked into a dispute already in progress. The
cause is concrete, the picture lands on the first read,
and the line can be said flat to a meeting room door.
"""

import os

ENTRY = (
    "Sorry I'm late, our office plant unionized overnight "
    "and I spent the morning negotiating its demand for "
    "a window seat."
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
