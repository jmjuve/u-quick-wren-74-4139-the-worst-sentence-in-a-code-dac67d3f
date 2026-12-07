#!/usr/bin/env python3
"""The Worst Sentence in a Code Review.

Produces a single line: the most painful sentence a developer could hear
from a reviewer. The sting here is the gap between the PR description and
the diff itself — a "minor refactor" that renames every variable across
two thousand lines while explaining nothing. The reviewer is not angry
about broken code; they are lost in a diff that relabels the whole world
and still says nothing about what it does.
"""

import os
from pathlib import Path

ENTRY = (
    "Your PR description says 'minor refactor', yet this 2,000-line "
    "diff renames every variable and I still can't tell what it does."
)


def build_entry() -> str:
    text = ENTRY
    # One sentence, no extra beats: a period followed by a space anywhere
    # before the end would smuggle a second sentence into the line.
    body = text.rstrip()
    if any(mark in body[:-1] for mark in (". ", "! ", "? ")):
        raise ValueError("entry must be one sentence")
    return text


def validate(text: str) -> None:
    if not text or not text.strip():
        raise ValueError("entry must not be empty")
    if len(text) < 1 or len(text) > 280:
        raise ValueError(f"entry must be 1-280 chars, got {len(text)}")
    if "\n" in text.strip():
        raise ValueError("entry must be a single line")
    if "PR" not in text or "diff" not in text:
        raise ValueError("entry must name the PR and the diff")
    if not any(ch.isdigit() for ch in text):
        raise ValueError("entry must carry a concrete detail")


def main() -> None:
    text = build_entry()
    validate(text)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(text + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
