"""The Honest Excuse: deterministically write one line to /output/entry.txt."""

import os

LINE = (
    "I did the easy 90% on Monday and then avoided the last 10% for three "
    "days, because it needed a question I was embarrassed to ask you on Monday."
)


def main() -> None:
    output_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    directory = os.path.dirname(output_path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(output_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
