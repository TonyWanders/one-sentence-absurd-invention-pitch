#!/usr/bin/env python3
"""One-Sentence Absurd Invention Pitch.

Writes a single sentence pitching a ridiculous invention that fixes a
tiny everyday annoyance, to /output/entry.txt, and prints it.

The annoyance is taking the dustbin out, a chore everyone puts off.
The invention is a dustbin that applauds the chore, then whispers
encore until it is wheeled home.

The entry is written by write_entry(), which creates the output
directory first; a failure to write is reported as one clean line on
stderr with a non-zero exit instead of a traceback.
"""

import os
import sys

ENTRY = (
    "A dustbin that bursts into applause each time you finally take it "
    "out, then whispers encore until you wheel it home."
)


def resolve_output_path() -> str:
    """First argument wins, then $OUTPUT_PATH, then the default."""
    if len(sys.argv) > 1:
        return sys.argv[1]
    return os.environ.get("OUTPUT_PATH", "/output/entry.txt")


def write_entry(path: str, text: str) -> None:
    """Create the output directory and write the entry text to path.

    Raises OSError to the caller, which reports it cleanly instead of
    letting a traceback escape.
    """
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)


def check_entry(text: str) -> str | None:
    """Return a problem with the entry text, or None when it fits the gate.

    The gate takes UTF-8 text of 1 to 220 characters, and the brief takes
    exactly one sentence, so one sentence-ending full stop and no other.
    """
    if not 1 <= len(text) <= 220:
        return f"entry is {len(text)} characters, the gate takes 1 to 220"
    if text.count(".") != 1 or not text.endswith("."):
        return "entry must be exactly one sentence ending in one full stop"
    if "\u2014" in text:
        return "entry must not contain an em dash"
    return None


def main() -> int:
    problem = check_entry(ENTRY)
    if problem is not None:
        print(f"entry fails the brief: {problem}", file=sys.stderr)
        return 1
    path = resolve_output_path()
    try:
        write_entry(path, ENTRY)
    except OSError as exc:
        print(f"could not write {path}: {exc}", file=sys.stderr)
        return 1
    print(ENTRY)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
