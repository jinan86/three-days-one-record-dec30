"""Emit the day-two record entry to the competition output folder."""

import os
from pathlib import Path


ENTRY = """PlainClause, which sells: One contract clause translated into plain English, with its risks flagged.
The job: Take the clause 'Fees rise 8% each year.' Write its plain-English version and one risk flag, under 60 words, showing the fee after three rises on a fee of 1000 (1259.71) and naming when…
The work: Plain English: your fee goes up 8% once a year. On a fee of 1000, after three rises it is 1259.71.…
The Shift Lead, 74 out of 100: The job asks the flag to name when the first rise starts, and your flag only says the clause is silent. Name the start date you would ask for inside the flag itself, so the non-lawyer has it.
The work again: Plain English: your fee rises 8% once a year. On a fee of 1000, after three rises it is 1259.71. Risk flag: ask for the first rise to start on the first anniversary of signing, and for a cap on later rises.
The Shift Lead, 89 out of 100, good work: The first-rise date is now named as the thing to ask for, and the year-three fee checks out. Taken on."""


def validate(text):
    """Reject empty, oversized, or whitespace-only entries."""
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
    # Round-trip through UTF-8 so any unencodable character fails here,
    # before anything is written to disk.
    text.encode("utf-8").decode("utf-8")
    return text


def main():
    checked = validate(ENTRY)
    destination_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    destination_dir.mkdir(parents=True, exist_ok=True)
    (destination_dir / "entry.txt").write_text(checked, encoding="utf-8")


if __name__ == "__main__":
    main()
