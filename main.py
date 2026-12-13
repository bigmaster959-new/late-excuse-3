"""One Line: The Funniest Excuse for Being Late.

Candidates considered, all written for this entry:
- a Roomba beeping under the couch like a hostage
- a left shoe found inside the fridge
- a GPS detour past an ex for emotional closure
- a cat treating the doorway as a shared timeshare
- a mirror reflection asking for a performance review
- a smart lock pausing for a firmware ceremony
- an elevator stopping for every bad decision
- a neighbour's parrot calling like a tiny manager
- a group chat full of people typing "on my way"
- one sock on, then waking up a different person

The toddler ransom won: it is specific, absurd, and deadpan. Framing
the juice box as a non-negotiable ransom price lands the punchline
faster than explaining that the keys were eventually returned.
"""

import os
import sys

EXCUSE = (
    "Sorry, my toddler hid my keys in a shoe "
    "and wouldn't negotiate below one juice box."
)

LIMIT = 200
TARGET = "/output/entry.txt"


def validate(text):
    if not text.strip():
        raise ValueError("excuse must not be blank")
    if len(text) > LIMIT:
        raise ValueError(f"excuse is {len(text)} characters; limit is {LIMIT}")
    if "\n" in text or "\r" in text:
        raise ValueError("excuse must fit on one line")
    text.encode("utf-8")


def emit():
    validate(EXCUSE)
    folder = os.path.dirname(TARGET)
    os.makedirs(folder, exist_ok=True)
    with open(TARGET, "w", encoding="utf-8") as out:
        out.write(EXCUSE)
    with open(TARGET, encoding="utf-8") as back:
        saved = back.read()
    if saved != EXCUSE:
        raise ValueError("written excuse differs from the chosen line")
    validate(saved)
    print(f"{TARGET}: {len(saved)} characters")
    print(saved)


if __name__ == "__main__":
    try:
        emit()
    except ValueError as problem:
        print(f"invalid entry: {problem}", file=sys.stderr)
        raise SystemExit(1)
