"""Fridge complaint entry for the make.fun one-line bounty.

The fridge has kept receipts all night: fourteen openings, the cheese
taken at 2:13, and the milk left behind to expire as a witness. Its
complaint ends as a rent demand with a threat the leftovers can hear.
"""

import os

COMPLAINT = (
    "You opened me 14 times last night, took the cheese at 2:13, "
    "and left the milk to expire as a witness. Pay rent by Friday, "
    "or I tell the leftovers everything."
)

MAX_CHARACTERS = 280
OUTPUT_PATH = "/output/entry.txt"


def validate(line: str) -> None:
    """Check the judged line against the kit gate before writing it."""
    assert line.strip(), "complaint must not be blank"
    assert "\n" not in line, "complaint must stay on one line"
    assert len(line) <= MAX_CHARACTERS, (
        f"complaint is {len(line)} characters, over the {MAX_CHARACTERS} cap"
    )


def main() -> None:
    validate(COMPLAINT)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(COMPLAINT)


if __name__ == "__main__":
    main()
