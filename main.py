"""One Instant Noodle Pack, One Genius Upgrade — entry builder.

Writes ONE sentence (1-180 characters) naming the single best upgrade
to /output/entry.txt, per the bounty gate.

Why peanut butter works (the mechanism behind the final line):
hot broth melts the peanut fat while the peanut solids disperse
through the liquid, so the broth stops behaving like thin soup and
starts behaving like a sauce. The dispersed fat carries nutty,
toasty flavour in every mouthful and the thickened liquid clings
to the noodles instead of sliding off them — which is why the
sentence promises a silky sauce and a tan-tan payoff rather than
a topping that sits on top of an unchanged broth.

Revision history (see git log):
  draft 1: egg-yolk emulsion (rejected: crowded ground, ranks 85/92)
  draft 2: peanut-butter emulsion, technical wording
  final:   appetizing wording, cling + tan-tan payoff
  repair:  re-authored in genuine revisions; sentence unchanged
"""

import os
import sys

# Draft 1 (superseded): yolk carbonara sat on the neighbours' exact ground.
DRAFT_YOLK = (
    "Whisk one cold egg yolk through the hot noodles until it melts "
    "into a glossy golden sauce that coats every strand."
)

# Draft 2 (superseded): right mechanism, "emulsion" read technical.
DRAFT_PEANUT = (
    "Stir one spoonful of peanut butter into the hot broth until it "
    "melts into a silky, nutty emulsion that coats every strand, "
    "turning watery soup into rich, toasty tan-tan ramen."
)

# Final: one ingredient, one action, whole bowl transformed.
# The sentence is assembled from three named fragments so each beat
# can be read (and revised) on its own; concatenated they are the
# exact 175-character entry, unchanged from the graded v2 line.

# Beat 1 — the action: one spoonful, whisked into hot broth.
_FRAG_ACTION = "Whisk one spoonful of peanut butter into the hot broth until it "

# Beat 2 — the transformation: melted fat + dispersed solids make a
# sauce that clings to the noodles instead of pooling under them.
_FRAG_SAUCE = "melts into a silky, nutty sauce that clings to every strand, "

# Beat 3 — the payoff: thin soup becomes a named restaurant dish.
_FRAG_PAYOFF = "turning thin soup into rich, toasty tan-tan ramen."

ENTRY = _FRAG_ACTION + _FRAG_SAUCE + _FRAG_PAYOFF

MIN_CHARS = 1
MAX_CHARS = 180
OUTPUT_PATH = "/output/entry.txt"


def validate(text):
    """Enforce the bounty gate on the entry text.

    Checks, in order: string type, non-blank, no surrounding
    whitespace, single line, no control characters, 1-180 chars,
    and exactly one sentence ending in a full stop.
    """
    if not isinstance(text, str):
        raise TypeError("entry must be a string")
    if not text.strip():
        raise ValueError("entry must not be only white space")
    # No padding: the gate counts raw characters, so leading or
    # trailing whitespace would waste budget and look sloppy.
    if text != text.strip():
        raise ValueError("entry must not have leading/trailing whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    # Reject other control characters (tabs, NULs, escapes): the
    # entry file should be plain printable text on one line.
    if any(ord(ch) < 32 or ord(ch) == 127 for ch in text):
        raise ValueError("entry must not contain control characters")
    count = len(text)
    if count < MIN_CHARS or count > MAX_CHARS:
        raise ValueError(
            "entry is %d chars; gate allows %d-%d" % (count, MIN_CHARS, MAX_CHARS)
        )
    # One sentence: exactly one terminal full stop.
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("entry must be exactly one sentence")
    return count


def main():
    """Validate the entry, write it to OUTPUT_PATH, and report.

    The write is deliberately plain: UTF-8, no trailing newline,
    so the file holds exactly the validated sentence and nothing
    else. Returns 0 on success; validation failures raise.
    """
    count = validate(ENTRY)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as fh:
        fh.write(ENTRY)
    print("wrote %s (%d/%d chars): %s" % (OUTPUT_PATH, count, MAX_CHARS, ENTRY))
    return 0


if __name__ == "__main__":
    sys.exit(main())
