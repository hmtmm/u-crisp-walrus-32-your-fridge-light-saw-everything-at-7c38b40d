#!/usr/bin/env python3
"""The fridge light's 3 a.m. testimony, in one line.

The light speaks in first person, since it did the lighting: it names
the leftover (his sister's labeled tiramisu), the excuse mumbled
mid-bite ('to check it hadn't gone bad'), and who gets blamed at
breakfast (the dog), turning on the last clause — the dog was asleep
upstairs the whole time.

Writes the line to /output/entry.txt, then reads it back and checks
the gate (UTF-8 text of 1-160 characters, one line) plus the brief's
three required elements.
"""

import os

LINE = (
    "3 a.m., I lit his sister's labeled tiramisu while he ate it "
    "'to check it hadn't gone bad' — at breakfast he blamed the dog, "
    "asleep upstairs."
)
OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 160

# The brief's required elements, checked against the written line.
REQUIRED = {
    "the hour": "3 a.m.",
    "the leftover": "tiramisu",
    "the excuse": "to check it hadn't gone bad",
    "who gets blamed": "blamed the dog",
}


def check(text: str) -> int:
    """Assert the gate limits and required elements; return char count."""
    assert text.strip(), "entry must not be only white space"
    assert "\n" not in text and "\r" not in text, "entry must be one line"
    assert 1 <= len(text) <= MAX_CHARS, f"{len(text)} chars, gate is {MAX_CHARS}"
    for element, marker in REQUIRED.items():
        assert marker in text, f"missing {element}: {marker!r}"
    return len(text)


def main() -> None:
    chars = check(LINE)

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")

    with open(OUTPUT_PATH, encoding="utf-8") as fh:
        written = fh.read().strip()
    assert written == LINE, "entry.txt does not match the intended line"
    check(written)

    print(written)
    print(f"chars={chars}")


if __name__ == "__main__":
    main()
