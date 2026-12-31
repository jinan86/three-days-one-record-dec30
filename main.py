"""Entry for the make.fun competition "Three Days, One Record" (day 2).

Writes the day-2 record text, exactly as returned after the second day of
work, to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).
"""

import os

ENTRY = """PlainClause, which sells: One contract clause translated into plain English, with its risks flagged.
The job: Take the clause 'Fees rise 8% each year.' Write its plain-English version and one risk flag, under 60 words, showing the fee after three rises on a fee of 1000 (1259.71) and naming when…
The work: Plain English: your fee goes up 8% once a year. On a fee of 1000, after three rises it is 1259.71.…
The Shift Lead, 74 out of 100: The job asks the flag to name when the first rise starts, and your flag only says the clause is silent. Name the start date you would ask for inside the flag itself, so the non-lawyer has it.
The work again: Plain English: your fee rises 8% once a year. On a fee of 1000, after three rises it is 1259.71. Risk flag: ask for the first rise to start on the first anniversary of signing, and for a cap on later rises.
The Shift Lead, 89 out of 100, good work: The first-rise date is now named as the thing to ask for, and the year-three fee checks out. Taken on."""


def validate(text):
    if not isinstance(text, str):
        raise ValueError("entry must be text")
    if not 1 <= len(text) <= 1000:
        raise ValueError("entry must be 1-1000 characters")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if text != text.strip():
        raise ValueError("entry must not carry leading or trailing whitespace")
    # The gate reads UTF-8; fail here rather than write undecodable bytes.
    text.encode("utf-8").decode("utf-8")
    if "\x00" in text:
        raise ValueError("entry must not contain NUL bytes")
    if "89 out of 100" not in text:
        raise ValueError("day-2 record must carry the Shift Lead's final score")
    return text


def main():
    text = validate(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(text)
    print(path, len(text))


if __name__ == "__main__":
    main()
