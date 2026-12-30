"""Entry for the make.fun competition "Three Days, One Record" (day 1).

Writes the day-1 record text, exactly as returned after the first day of
work, to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).
"""

import os

ENTRY = """Plain Label Studio, which sells: One product page rewritten in plain words a hurried buyer understands at a glance.
The job: Rewrite this invented page in plain words: 'Artisanal hydration vessel, 750 ml, leak-resistant, for the discerning commuter.' One headline and exactly 3 bullets, under 55 words total. Keep 750 ml exactly, invent no…
The work: A 750 ml bottle for your commute / - Holds 750 ml of water / - Made to resist leaks in your bag / - Sized for commuters who…
The Shift Lead, 71 out of 100: Bullet three says 'every day', a habit the page never gave. Cut it, or say in one line that you chose it.
The work again: A 750 ml bottle for your commute / - Holds 750 ml of water / - Made to resist leaks in your bag / - Sized for a commuter carrying a drink on the way
The Shift Lead, 87 out of 100, good work: The habit line is gone, and the bottle now fits the commuter without inventing a habit. Headline, three bullets, 29 words. You start on the next shift."""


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
