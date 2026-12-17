"""Grandma's Funniest One-Liner — make.fun entry.

Writes one line (at most 120 characters) to /output/entry.txt:
the funniest text a grandma would send.

The joke is built like her messages are: a sweet opening, a little
detective work she is far too proud of, and a letter-style sign-off
on a text. She does not warn her grandchild about the boyfriend's
wife — she befriends her and books lunch.
"""

import os

LINE = (
    "Honey, I Googled your boyfriend: 4 stars, a boat, and a wife "
    "named Denise. She seems lovely. Lunch Tuesday. Love, Nana"
)

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def check(line: str) -> str:
    """Hold the line to the gate: one line, 1-120 UTF-8 characters."""
    assert "\n" not in line and "\r" not in line, "must be a single line"
    assert 1 <= len(line) <= 120, f"line is {len(line)} characters"
    assert line.strip(), "line must not be only whitespace"
    line.encode("utf-8")  # raises if not encodable as UTF-8
    return line


def main() -> None:
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(check(LINE) + "\n")


if __name__ == "__main__":
    main()
