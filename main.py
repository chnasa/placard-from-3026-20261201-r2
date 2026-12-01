#!/usr/bin/env python3
"""Write the 3026 museum placard to entry.txt.

The placard is one fixed sentence: 84 characters, 84 bytes, no trailing
newline. The program takes no input, reads no clock and uses no random
numbers, so repeated runs always produce the same file.
"""

import os
from pathlib import Path

# The placard text, split over two literals so no line runs long.
TEXT = (
    "Catalogued as Rosie, this robot vacuum roamed the house "
    "each night and was fed dust."
)


def main() -> None:
    # The bounty allows 1-280 characters; refuse to write anything else.
    size = len(TEXT.encode("utf-8"))
    if not 1 <= size <= 280:
        raise ValueError(f"placard is {size} bytes, outside the 1-280 limit")
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    # Only entry.txt is created; anything else in the folder is left alone.
    (output_dir / "entry.txt").write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
