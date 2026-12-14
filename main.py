#!/usr/bin/env python3
"""Round 7 entry for "What Your Phone Battery Really Thinks of You Wins".

Brief: one line, 25 words or fewer, in the voice of a phone battery
down to its last 3%, summing up the choices that led there. Funniest
first, sharp everyday relatability second, punchy economy third; one
specific detail from an ordinary week should do the work.

History shaping this round: round 4's bookshelf line (rank 324 of
4445, score about 58.8%) is still the best result, while round 5's
shower line (818 of 4637) and round 6's dreamed-workout line (1168
of 4757, about 43.5%) both fell away. The lesson is plain: a
specific ordinary failure, the battery as the injured party who
paid for it, and a short verdict landing last beats clever-witness
and fitness shapes. This round returns to that injured-party
structure with completely fresh concrete detail. Sunset, directions,
unsent drafts, bookshelf, charger, fridge, shower, five-minutes-away,
workout and fitness are all spent and avoided.

Three original candidates drafted in-session:

1. "I'm at 3% because you trusted your chef's instinct, tripled
   the chillies, then used me to order emergency yoghurt."
   CHOSEN. Pride, failure and remedy in one causal chain: the
   owner's faith in an instinct nobody certified, a chilli error
   anyone who cooks has made, and the battery spent last on
   ordering the one food that puts the fire out. "Used me" makes
   the battery the injured party who paid for the rescue, and
   "emergency yoghurt" lands last as a two-word verdict nobody
   sees coming. Nineteen words, no explaining.

2. "I'm at 3% because you changed your password to something
   unforgettable, forgot it by lunch, then used me to prove
   you're you."
   REJECTED. "Prove you're you" is a neat final twist and
   forgetting an unforgettable password by lunch is recognisable,
   but the injury is abstract account recovery rather than a
   concrete thing the battery visibly paid for, and the line
   reads clever where the brief rewards funny first.

3. "I'm at 3% because you said 'how hard can tiling be,' grouted
   yourself to the bathroom floor, then used me to call for
   rescue."
   REJECTED. Grouting yourself to the floor is a strong physical
   image, but home-improvement pride sits too close to round 4's
   bookshelf domain, and a rescue call is the generic emergency
   use every battery line reaches for; the verdict explains the
   situation instead of surprising.

The program is deterministic and uses only the standard library. It
prints the chosen line and writes it, with a trailing newline, to
entry.txt in MAKEFUN_OUTPUT_DIR when that variable is set, otherwise
in the current directory.
"""

import os
import sys

# The line in its three beats: the charge the battery states, the
# failure it paid for, and the verdict it delivers last.
CHARGE = "I'm at 3% because you"
FAILURE = "trusted your chef's instinct, tripled the chillies,"
VERDICT = "then used me to order emergency yoghurt."

WORD_LIMIT = 25
EXPECTED_WORDS = 19

# Angles spent in earlier rounds; none may reappear.
SPENT = (
    "sunset", "directions", "draft", "bookshelf", "charger",
    "fridge", "shower", "five minutes away", "workout", "fitness",
    "password", "tiling", "grouted",
)


def compose():
    """Assemble the single entry line from its beats, in order."""
    return " ".join((CHARGE, FAILURE, VERDICT))


def validate(line):
    """Raise ValueError unless the line obeys the brief exactly."""
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be exactly one line")
    if line != line.strip():
        raise ValueError("entry carries surrounding whitespace")
    words = line.split()
    if not 1 <= len(words) <= WORD_LIMIT:
        raise ValueError(
            f"entry is {len(words)} words; brief allows {WORD_LIMIT}"
        )
    if len(words) != EXPECTED_WORDS:
        raise ValueError(
            f"entry shape drifted: {len(words)} words, "
            f"expected {EXPECTED_WORDS}"
        )
    if not line.startswith("I'm at 3% because you "):
        raise ValueError("entry must open in the battery's voice at 3%")
    if line.count("3%") != 1:
        raise ValueError("the charge is stated exactly once")
    if not line.endswith("emergency yoghurt."):
        raise ValueError("the verdict must land last")
    lowered = line.lower()
    for angle in SPENT:
        if angle in lowered:
            raise ValueError(f"entry reuses a spent angle: {angle}")
    # Joke order is load-bearing: pride first, the chilli error
    # second, the battery spent on the remedy last. Any other
    # order spoils the verdict.
    beats = ("trusted your chef's instinct", "tripled the chillies,",
             "used me to order", "emergency yoghurt.")
    positions = [line.index(beat) for beat in beats]
    if positions != sorted(positions):
        raise ValueError("entry beats are out of order")
    # One ordinary detail carries the line; stacking a second
    # grievance (a recipe video, a map, an alarm) would dilute it.
    for extra in ("recipe", "video", "map", "alarm", "photo"):
        if extra in lowered:
            raise ValueError(f"entry stacks a second grievance: {extra}")
    return len(words)


def main():
    line = compose()
    word_count = validate(line)
    payload = line + "\n"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "."
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(payload)
    with open(path, encoding="utf-8") as handle:
        if handle.read() != payload:
            raise ValueError("read-back does not match the entry")
    sys.stdout.write(payload)
    print(f"({word_count} words)", file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
