#!/usr/bin/env python3
"""Placard from 3026 — make.fun bounty entry.

Writes a single deadpan museum wall card (one sentence, 84 characters)
to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).

Deterministic: no wall clock, no randomness, no network, no input files.
The text is a fixed constant; every run writes the same bytes.
"""

import os
from pathlib import Path

ENTRY = "Catalogued as Rosie, this robot vacuum roamed the house each night and was fed dust."


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    # Only our own file is written; nothing else in the output dir is touched.
    # No trailing newline: entry.txt is exactly len(ENTRY) bytes = 84.
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
