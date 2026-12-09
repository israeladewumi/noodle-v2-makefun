"""One Instant Noodle Pack, One Genius Upgrade — entry builder.

Writes ONE sentence (1-180 characters) naming the single best upgrade
to /output/entry.txt, per the bounty gate.

Revision history (see git log):
  draft 1: egg-yolk emulsion (rejected: crowded ground, ranks 85/92)
  draft 2: peanut-butter emulsion, technical wording
  final:   appetizing wording, cling + tan-tan payoff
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
ENTRY = (
    "Whisk one spoonful of peanut butter into the hot broth until it "
    "melts into a silky, nutty sauce that clings to every strand, "
    "turning thin soup into rich, toasty tan-tan ramen."
)

MIN_CHARS = 1
MAX_CHARS = 180
OUTPUT_PATH = "/output/entry.txt"


def validate(text):
    """Enforce the bounty gate: UTF-8 text, 1-180 chars, not blank."""
    if not isinstance(text, str):
        raise TypeError("entry must be a string")
    if not text.strip():
        raise ValueError("entry must not be only white space")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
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
    count = validate(ENTRY)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as fh:
        fh.write(ENTRY)
    print("wrote %s (%d chars)" % (OUTPUT_PATH, count))
    return 0


if __name__ == "__main__":
    sys.exit(main())
