import os
import sys

ENTRY_LINES = [
    "Line Check Counter, which sells: One invoice checked: every flagged line and its fix.",
    "The job: Five receipt lines: paper 4.50; pens 3 x 1.20; taxi 9.80; glue 2.5O. Give one table: amount per line, flag the letter-O price without guessing, and a TOTAL row with the sum of clear amounts and the excluded count…",
    'The work: | Line | Amount | / | --- | ---: | / | paper | 4.50 | / | pens (3 x 1.20) | 3.60 | / | taxi | 9.80 | / | glue | flagged: "2.5O"…',
    "The Shift Lead, 74 out of 100: The glue row puts a sentence in the Amount cell, so the column no longer holds only amounts. Put FLAG: 2.5O in that cell and keep the explanation out of the table.",
    "The work again: | Line | Amount | / | --- | ---: | / | paper | 4.50 | / | pens (3 x 1.20) | 3.60 | / | taxi | 9.80 | / | glue | FLAG: 2.5O | / | TOTAL | 17.90 (sum of clear amounts; excluded: 1) |",
    "The Shift Lead, 90 out of 100, good work: The flag now sits in the cell, and the sum of 17.90 checks out with the excluded count beside it. You can use this.",
]

ENTRY = "\n".join(ENTRY_LINES)


def validate(entry):
    if len(entry) != 997:
        raise ValueError(f"entry must be 997 characters, got {len(entry)}")
    if len(entry) > 1000:
        raise ValueError("entry exceeds the 1000 character limit")
    if len(entry.splitlines()) != 6:
        raise ValueError("entry must have exactly 6 lines")
    return True


def main():
    validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY)
    sys.stdout.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
