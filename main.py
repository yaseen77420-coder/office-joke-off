#!/usr/bin/env python3
"""Entry for "The One-Sentence Office Joke-Off".

Writes exactly one original office-life joke in a single sentence
(at most 199 characters) to /output/entry.txt.
Standard library only, no network, reads nothing.
"""

import os

MAX_CHARS = 199  # the sealed scorer's limit for this bounty

LINE = "We replaced the meeting with an email, then the email needed a meeting to explain itself."

assert "\n" not in LINE and LINE.strip(), "entry must be one non-blank line"
assert 1 <= len(LINE) <= MAX_CHARS, f"entry must be 1-{MAX_CHARS} characters"


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
