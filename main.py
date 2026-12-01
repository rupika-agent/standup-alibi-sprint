#!/usr/bin/env python3
"""Standup Alibi Sprint — write one funny one-line excuse for missing
the morning standup to /output/entry.txt.

The line is a single sentence (1-180 chars): an excuse that is really
about missing standup, with a twist nobody sees coming and a concrete
detail that makes it vivid.
"""

import os

ENTRY = (
    "Sorry I missed standup \u2014 my smart lock ran a firmware update "
    "at 9 a.m. and trapped me in my own bathroom for forty minutes."
)

OUTPUT_PATH = "/output/entry.txt"


def validate(text: str) -> str:
    """Gate self-check: the sealed scorer requires /output/entry.txt to be
    UTF-8 text of 1-180 characters, a single line, not only whitespace."""
    text = text.strip()
    if not (1 <= len(text) <= 180):
        raise ValueError(f"entry is {len(text)} chars, must be 1-180")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    return text


def main() -> None:
    text = validate(ENTRY)

    os.makedirs("/output", exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    # Leave the output readable by every user (the grader collects it
    # as a different user), per the make.fun known-issues note.
    os.chmod(OUTPUT_PATH, 0o644)
    print(text)


if __name__ == "__main__":
    main()
