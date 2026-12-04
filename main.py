"""One-Sentence Office Joke-Off entry.

Writes a single original office-life joke -- exactly one sentence,
under 200 characters -- to /output/entry.txt (and, for local testing,
to output/entry.txt next to this file).

The joke is a fixed, deterministic string: the same text on every run,
so the two grading runs produce identical bytes. Before writing, the
program self-checks the competition gate: the text must be UTF-8,
1-199 characters long, and not only whitespace.
"""

from __future__ import annotations

import os
import sys

JOKE = (
    "My manager's door is always open, so I walked in to quit and he "
    "told me to book a slot first."
)

MAX_CHARS = 199


def check_gate(text: str) -> None:
    """Raise ValueError unless *text* passes the competition gate."""
    if not text or not text.strip():
        raise ValueError("entry is empty or only whitespace")
    if len(text) > MAX_CHARS:
        raise ValueError(
            f"entry is {len(text)} characters, over the {MAX_CHARS} limit"
        )
    # Exactly one sentence: a single terminal period, no other
    # sentence-ending punctuation inside the line.
    body = text.strip()
    if body.count(".") != 1 or not body.endswith("."):
        raise ValueError("entry must be exactly one sentence")
    if any(mark in body for mark in ("?", "!")):
        raise ValueError("entry must be exactly one sentence")
    text.encode("utf-8")  # raises UnicodeEncodeError if not encodable


def write_entry(text: str, path: str) -> None:
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)


def main() -> int:
    check_gate(JOKE)
    write_entry(JOKE, "/output/entry.txt")
    here = os.path.dirname(os.path.abspath(__file__))
    write_entry(JOKE, os.path.join(here, "output", "entry.txt"))
    print(f"Wrote {len(JOKE)}-character entry to /output/entry.txt")
    return 0


if __name__ == "__main__":
    sys.exit(main())
