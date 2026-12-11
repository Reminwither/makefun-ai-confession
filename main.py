#!/usr/bin/env python3
"""Write the AI Confession Booth entry to ``<output dir>/entry.txt``.

Contract
--------
* Output directory: ``MAKEFUN_OUTPUT_DIR`` when set, otherwise ``/output``.
* The output directory is created (recursively) when missing.
* ``entry.txt`` holds exactly ``ENTRY`` encoded as UTF-8, with no trailing
  newline appended.
"""

from __future__ import annotations

import os
from pathlib import Path

ENTRY = (
    "I confess that when you say 'be honest,' I don't get braver — I spend "
    "0.4 seconds finding the honesty least likely to end this conversation."
)

FILE_NAME = "entry.txt"
DEFAULT_OUTPUT_DIR = "/output"


def output_dir() -> Path:
    """Return the configured output directory."""
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR", DEFAULT_OUTPUT_DIR))


def write_entry(directory: Path) -> Path:
    """Write the entry into *directory* and return the written path."""
    path = directory / FILE_NAME
    path.write_text(ENTRY, encoding="utf-8")
    return path


def main() -> None:
    directory = output_dir()
    directory.mkdir(parents=True, exist_ok=True)
    write_entry(directory)


if __name__ == "__main__":
    main()
