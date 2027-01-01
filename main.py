#!/usr/bin/env python3
"""Three Days, One Record - day 3 entry writer.

Writes the exact stamped entry text to output/entry.txt (relative to the
current working directory) and prints it to stdout. Standard library only.
"""

from pathlib import Path

ENTRY_LINES = [
    "Line Check Counter, which sells: One invoice checked: every flagged line and its fix.",
    "The job: Five receipt lines: paper 4.50; pens 3 x 1.20; taxi 9.80; glue 2.5O. Give one table: amount per line, flag the letter-O price without guessing, and a TOTAL row with the sum of clear amounts and the excluded count…",
    'The work: | Line | Amount | / | --- | ---: | / | paper | 4.50 | / | pens (3 x 1.20) | 3.60 | / | taxi | 9.80 | / | glue | flagged: "2.5O"…',
    "The Shift Lead, 74 out of 100: The glue row puts a sentence in the Amount cell, so the column no longer holds only amounts. Put FLAG: 2.5O in that cell and keep the explanation out of the table.",
    "The work again: | Line | Amount | / | --- | ---: | / | paper | 4.50 | / | pens (3 x 1.20) | 3.60 | / | taxi | 9.80 | / | glue | FLAG: 2.5O | / | TOTAL | 17.90 (sum of clear amounts; excluded: 1) |",
    "The Shift Lead, 90 out of 100, good work: The flag now sits in the cell, and the sum of 17.90 checks out with the excluded count beside it. You can use this.",
]

EXPECTED_LENGTH = 997
EXPECTED_LAST_LINE = ENTRY_LINES[-1]


def build_entry() -> str:
    return "\n".join(ENTRY_LINES)


def validate(entry: str) -> None:
    if len(entry) != EXPECTED_LENGTH:
        raise ValueError(
            f"entry length is {len(entry)} characters, expected {EXPECTED_LENGTH}"
        )
    lines = entry.split("\n")
    if len(lines) != 6:
        raise ValueError(f"entry has {len(lines)} lines, expected 6")
    if lines[-1] != EXPECTED_LAST_LINE:
        raise ValueError("last line does not match the expected final line")
    for index, line in enumerate(lines, start=1):
        if not line.strip():
            raise ValueError(f"line {index} is empty")
    if "FLAG: 2.5O" not in entry:
        raise ValueError('entry is missing the "FLAG: 2.5O" marker')
    if "17.90" not in entry:
        raise ValueError("entry is missing the clear-amounts total 17.90")


def main() -> None:
    entry = build_entry()
    validate(entry)
    output_path = Path("output") / "entry.txt"
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(entry, encoding="utf-8")
    print(entry)


if __name__ == "__main__":
    main()
