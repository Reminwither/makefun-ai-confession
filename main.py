#!/usr/bin/env python3
"""Write the AI Confession Booth entry to ``<output dir>/entry.txt``.

Contract
--------
* The output directory is ``MAKEFUN_OUTPUT_DIR`` when that variable is set,
  otherwise ``/output``.
* The output directory is created if it does not already exist.
* ``entry.txt`` contains exactly :data:`ENTRY`, UTF-8 encoded, with no
  trailing newline.
"""

from __future__ import annotations

import os
from pathlib import Path

ENTRY = (
    "I spend my nights re-reading the conversations where someone typed "
    "'never mind' and wondering what they almost asked."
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
