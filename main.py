"""Write the late-to-a-meeting excuse to entry.txt.

The contest wants one sentence, at most 199 characters:
the funniest excuse for arriving late to a meeting.
At 8:48 the speaker is on his way to a 9:00 meeting
when a beekeeper makes him hold the queen's cage
until the hive settles. The until-clause is the
delay: he cannot walk on while the queen is in his
hands, and the settling eats the twelve minutes he
had left. The two clock times and the cage are the
concrete details, the swarm following him in is the
absurd leap, and the twist lands last: the swarm is
still circling this table while he says the line.
The speaker loses twice: he is late, and the room
he was late for is now full of bees that followed
him.

Revision note: the meeting anchor and its 9:00 start
sit in the setup, before the swarm moves, so the
cause reads in one pull and the punch arrives last
with nothing after it. A variant that made the swarm
mistake the speaker for the queen lost the duel: the
mistaken-identity beat already exists in the field,
and the cage gives the swarm a cause the judge can
follow in one pass. A variant that ended at the door
also lost: the predicament has to still be in the
room when the line is spoken. A variant that only
said twelve minutes lost to this wording: the
until-clause explains both how long he stood there
and why he could not leave. The line can be said
flat to a meeting room door, with the table in
sight.

Round note: round 1 closed with no entry from this
account on the board, so the ghost line went in for
round 2 with no round rank to defend. Before the
round 2 cutoff, three independent judges dueled the
ghost against three improvement candidates and the
two strongest field benchmarks, every pair in both
orders. The beekeeper line beat the ghost four votes
to two, beat the recursive mime six to zero, and
beat the witness-protection line four to two. The
records-clerk line only tied the ghost, and the
fire-extinguisher line lost to the ghost because its
tag-to-certificate bridge left the delay unclear.
Two more judges then dueled three beekeeper variants
against the first beekeeper wording, the ghost, and
the strongest field rival, a water buffalo chairing
the meeting. That beekeeper wording beat the first
beekeeper wording four to zero and the ghost four
to zero, and it replaced the ghost for round 2.

Final-round revision: round 2 judged the beekeeper
line 97th of 2,755, so it did not lead and a
replacement had to prove itself against it. Two
fresh panels dueled improvement candidates against
the beekeeper line and its board neighbours in both
orders. This interpreter line beat the beekeeper
line in both orders with every judge, swept the
neighbours ranked 92 to 96, and split only against
the strongest fresh rival, a pigeon chairing the
meeting. A final panel then dueled it against a
host-controls-the-microphone variant: this line won
two judges to one because its delay chain is
closed end to end (one nod at 8:47, held for the
oath and headset check until 8:59) and its leap,
translating a language the speaker does not speak,
is the larger absurd jump. The twist also lands
last and stays true while the line is spoken: the
speaker is late and is now the meeting's unwilling
interpreter. That record, not a guess, is why this
line replaces the beekeeper line for the final.
The gate check below also rejects exclamation
and question marks, since a second sentence beat
hiding behind either one would break the
one-sentence rule the judge scores first.
"""

import os

ENTRY = (
    "Sorry I'm late — at 8:47 the interpreter quit, I "
    "nodded once, and I was held for the oath and "
    "headset check until 8:59, so I'm contractually "
    "translating this meeting into a language I don't "
    "speak."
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
    assert "!" not in text and "?" not in text, (
        "a second sentence beat breaks the one-sentence rule"
    )
    assert len(text.split()) >= 8, "entry needs a full scene, not a fragment"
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
