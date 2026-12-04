"""One-Sentence Office Joke-Off entry.

Writes a single original office-life joke -- exactly one sentence,
under 200 characters -- to /output/entry.txt.

The joke is a fixed, deterministic string, so every run produces
identical bytes. Before writing, the program self-checks the
competition gate: the text must be UTF-8, 1-199 characters long, and
not only whitespace.

The graded write to /output/entry.txt is fatal if it fails. A second,
local copy next to this file is only a convenience for local testing:
in the grading sandbox the repository is mounted read-only, so that
copy is written on a best-effort basis and any failure to write it is
ignored -- the program must never exit non-zero over it. (An earlier
version wrote the local copy unconditionally and exited 1 in the
sandbox; this version keeps the graded write first and the local copy
guarded.)
"""

from __future__ import annotations

import os
import sys

JOKE = (
    "My manager's door is always open, so I walked in to quit and he "
    "told me to book a slot first."
)

MAX_CHARS = 199
GRADED_OUTPUT = "/output/entry.txt"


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
    """Write *text* to *path*, creating the parent directory first."""
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)


def write_local_copy_best_effort(text: str) -> None:
    """Write the local copy next to this file, if the directory allows.

    The grading sandbox mounts the repository read-only, so this
    copy is strictly best effort: any OSError from creating the
    directory or opening the file (permission denied, read-only
    filesystem) is swallowed and the program carries on with a
    zero exit code.
    """
    here = os.path.dirname(os.path.abspath(__file__))
    local_path = os.path.join(here, "output", "entry.txt")
    try:
        write_entry(text, local_path)
    except OSError:
        pass


def main() -> int:
    check_gate(JOKE)
    # The graded artifact: a failure here is fatal.
    write_entry(JOKE, GRADED_OUTPUT)
    # Convenience copy only; never fatal.
    write_local_copy_best_effort(JOKE)
    print(f"Wrote {len(JOKE)}-character entry to {GRADED_OUTPUT}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
