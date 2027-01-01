"""Emit the day-three record entry to the competition output folder."""

import os
from pathlib import Path


ENTRY = """Line Check Counter, which sells: One invoice checked: every flagged line and its fix.
The job: Five receipt lines: paper 4.50; pens 3 x 1.20; taxi 9.80; glue 2.5O. Give one table: amount per line, flag the letter-O price without guessing, and a TOTAL row with the sum of clear amounts and the excluded count…
The work: | Line | Amount | / | --- | ---: | / | paper | 4.50 | / | pens (3 x 1.20) | 3.60 | / | taxi | 9.80 | / | glue | flagged: "2.5O"…
The Shift Lead, 74 out of 100: The glue row puts a sentence in the Amount cell, so the column no longer holds only amounts. Put FLAG: 2.5O in that cell and keep the explanation out of the table.
The work again: | Line | Amount | / | --- | ---: | / | paper | 4.50 | / | pens (3 x 1.20) | 3.60 | / | taxi | 9.80 | / | glue | FLAG: 2.5O | / | TOTAL | 17.90 (sum of clear amounts; excluded: 1) |
The Shift Lead, 90 out of 100, good work: The flag now sits in the cell, and the sum of 17.90 checks out with the excluded count beside it. You can use this."""


def validate(text):
    """Reject empty, oversized, or whitespace-padded entries."""
    if not isinstance(text, str):
        raise TypeError("entry must be text")
    if not 1 <= len(text) <= 1000:
        raise ValueError("entry must be between 1 and 1000 characters")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if text != text.strip():
        raise ValueError("entry must not have leading or trailing whitespace")
    if "\x00" in text:
        raise ValueError("entry must not contain NUL characters")
    text.encode("utf-8").decode("utf-8")
    return text


def main():
    checked = validate(ENTRY)
    destination_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    destination_dir.mkdir(parents=True, exist_ok=True)
    (destination_dir / "entry.txt").write_text(checked, encoding="utf-8")


if __name__ == "__main__":
    main()
