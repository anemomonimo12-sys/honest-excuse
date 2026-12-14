"""The Honest Excuse: deterministically write one line to /output/entry.txt.

The joke is built as a confession in three beats: (1) the easy 90% was
genuinely done on Monday, so the speaker is not lazy; (2) the last 10%
was avoided for three days, which is the real delay; and (3) the blocker
was not technical at all, but embarrassment about asking a question that
would have been trivial on Monday and only got harder to ask each day.
"""

import os

# Competition gate: exactly one line of 1-280 characters.
MAX_CHARS = 280
MIN_CHARS = 1

LINE = (
    "I did the easy 90% on Monday and then avoided the last 10% for three "
    "days, because it needed a question I was embarrassed to ask you on Monday."
)


def validate(line: str) -> str:
    """Return ``line`` unchanged if it satisfies the one-line gate.

    Raises AssertionError before anything is written if the line is
    empty, over the character limit, or contains a line break, so a
    future edit to LINE can never silently produce an invalid entry.
    """
    assert MIN_CHARS <= len(line) <= MAX_CHARS, (
        f"excuse must be {MIN_CHARS}-{MAX_CHARS} chars, got {len(line)}"
    )
    assert "\n" not in line and "\r" not in line, "excuse must be one line"
    assert line == line.strip(), "excuse must not have surrounding whitespace"
    return line


def main() -> None:
    """Validate the excuse, then write it deterministically to the output."""
    line = validate(LINE)
    output_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    directory = os.path.dirname(output_path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(output_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(line + "\n")


if __name__ == "__main__":
    main()
