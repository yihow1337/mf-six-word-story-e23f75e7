#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Write the six-word story to the competition output directory.

The story lives in story.txt next to this file, so the text can be edited
without touching the program. Nothing here depends on the clock, the
environment or randomness, so every run writes the same bytes:

    Barista learned my name. Movers Thursday.
"""

import os
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
STORY_FILE = HERE / "story.txt"


def story() -> str:
    """Return the story as one line: single spaces, no surrounding blanks."""
    words = STORY_FILE.read_text(encoding="utf-8").split()
    return " ".join(words)


def output_dir() -> pathlib.Path:
    """The directory the grader reads, defaulting to /output."""
    return pathlib.Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")


def main() -> int:
    text = story()
    target = output_dir()
    target.mkdir(parents=True, exist_ok=True)
    # No trailing newline: the artifact is the story and nothing else.
    (target / "entry.txt").write_text(text, encoding="utf-8", newline="")
    print(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
