#!/usr/bin/env python3
"""One Line, One Whole Story -- FINAL round entry (make.fun free bounty).

The entry is one sentence that carries a whole story: setup, turn, payoff.

WIN METHOD -- three ORIGINAL candidates drafted in-session, sharpest wins:

  A (CHOSEN -- the wrong grave): "For forty-one years, Rosa Delgado
  watered the roses on plot 114 every Sunday morning, until the day the new
  groundskeeper told her the plot had been empty since 1983 -- and her
  husband, the man she had been visiting all those years, was buried two
  rows over, in 112."  The story engine is a REFRAME, not accumulation:
  the last clause ("buried two rows over, in 112") reframes the entire
  sentence in a single number. Most specific (named person, plot 114,
  1983, 112, every Sunday morning), freshest angle (a cemetery, not a
  letter/text/postman), most surprising twist (forty-one years of devotion
  aimed at the wrong grave), tightest wording (the punchline number is the
  last word), and it lands on FIRST read -- no inference needed.

  B (rejected -- the arson investigator): "Arson investigator Ray Calloway
  closed 118 fire cases in twenty-three years, until the night his own
  kitchen burned and the lab matched the accelerant to the can he had
  signed out in 2003 -- the year his younger brother died in the fire
  Calloway never solved."  The twist is muddy on first read: did he set
  the fire, sign the can out by mistake, or just fail to solve it? The
  judge has to guess what happened, so the punchline never lands clean.

  C (rejected -- the priest): "Father Okafor heard forty thousand
  confessions in fifty years and never once broke the seal, until the
  morning his own son knelt in the booth and confessed to the murder the
  priest had committed in 1974 -- so the priest absolved him, then walked
  to the police station and turned himself in."  A real twist, but it needs
  a beat of inference (why would the son confess to a murder he did not
  commit?) and at 52 words it is the loosest of the three.

Why this differs from v1/v2: both earlier entries ran the SAME engine --
"someone quietly accumulates unsent things for years, twist: they were
his own" (v1: Mara's 214 unsent texts, rank 1646 of 1960; v2: the
postman's stamped-but-never-mailed birthday cards, rank 3215 of 3234).
That engine has now failed twice. This entry drops it entirely: no
letters, no cards, no texts, no postman, no Mara, nothing unsent. The
engine here is misdirected devotion exposed by a single number -- the
story is not what she kept, it is where she was standing all along.

The program is deterministic and stdlib-only. It writes the entry line
to the absolute path /output/entry.txt ONLY -- never a relative entry.txt
anywhere, because the grader's working directory is not writable and a
relative write exits 1. It verifies on the way out: exactly one sentence,
the pinned word/character counts, every arc beat present, and a read-back
round-trip that matches byte for byte.
"""

import os
import sys

ENTRY = (
    "For forty-one years, Rosa Delgado watered the roses on plot 114 every "
    "Sunday morning, until the day the new groundskeeper told her the plot "
    "had been empty since 1983 \u2014 and her husband, the man she had been "
    "visiting all those years, was buried two rows over, in 112."
)

# Pinned shape of the submitted line (counted by this program, see gates).
EXPECTED_WORDS = 49
EXPECTED_CHARS = 265

# The three arc beats, each as a phrase that must appear in the line.
ARC_BEATS = (
    "plot 114",             # setup: the grave she tends every Sunday
    "empty since 1983",     # turn: the plot was never his
    "in 112",               # payoff: the number that reframes the line
)

# The punchline is the last word: the reframe number. The entry must end
# on it, name its protagonist, and carry the turn year -- the three facts
# the reframe depends on. The two plot numbers must differ: the grave she
# tended (114) is not the grave he is in (112).
PUNCHLINE = "in 112."
PROTAGONIST = "Rosa Delgado"
TURN_YEAR = "1983"

# The reframe turns on two DIFFERENT plot numbers: the grave she tended
# (114) and the grave he is actually in (112). If they ever matched, the
# twist would vanish, so both must appear and must differ.
TENDED_PLOT = "114"
TRUE_PLOT = "112"

OUT_PATH = "/output/entry.txt"


def count_sentences(text):
    """One sentence = exactly one sentence-terminating period.

    The line uses no abbreviations, so stripping the single trailing period
    and counting what remains is exact.
    """
    body = text.strip()
    if body.endswith("."):
        body = body[:-1]
    return body.count(".") + 1


def check(entry):
    """Run every gate; return a list of failures (empty means pass)."""
    failures = []
    if count_sentences(entry) != 1:
        failures.append("not exactly one sentence")
    words = entry.split()
    if len(words) != EXPECTED_WORDS:
        failures.append("word count %d, expected %d" % (len(words), EXPECTED_WORDS))
    if len(entry) != EXPECTED_CHARS:
        failures.append("char count %d, expected %d" % (len(entry), EXPECTED_CHARS))
    for beat in ARC_BEATS:
        if beat not in entry:
            failures.append("arc beat missing: %r" % beat)
    if not entry.endswith(PUNCHLINE):
        failures.append("must end with the punchline %r" % PUNCHLINE)
    if PROTAGONIST not in entry:
        failures.append("protagonist missing: %r" % PROTAGONIST)
    if TURN_YEAR not in entry:
        failures.append("turn year missing: %r" % TURN_YEAR)
    if TENDED_PLOT not in entry or TRUE_PLOT not in entry:
        failures.append("both plot numbers must appear: %r and %r"
                        % (TENDED_PLOT, TRUE_PLOT))
    if TENDED_PLOT == TRUE_PLOT:
        failures.append("tended and true plots must differ")
    return failures


def main():
    failures = check(ENTRY)
    if failures:
        for failure in failures:
            print("GATE FAIL: %s" % failure, file=sys.stderr)
        return 1

    # Absolute output path only -- never a relative entry.txt anywhere.
    os.makedirs(os.path.dirname(OUT_PATH), exist_ok=True)
    with open(OUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")

    # Read-back round-trip: what landed on disk must be the line, byte exact.
    with open(OUT_PATH, "r", encoding="utf-8") as handle:
        on_disk = handle.read()
    if on_disk != ENTRY + "\n":
        print("GATE FAIL: read-back mismatch", file=sys.stderr)
        return 1

    print(ENTRY)
    print("words: %d  chars: %d  sentences: 1  beats: %d/3"
          % (len(ENTRY.split()), len(ENTRY), len(ARC_BEATS)))
    print("wrote %s" % OUT_PATH)
    return 0


if __name__ == "__main__":
    sys.exit(main())
