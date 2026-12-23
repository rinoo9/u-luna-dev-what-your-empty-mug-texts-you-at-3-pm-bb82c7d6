#!/usr/bin/env python3
"""One text message from an empty desk mug at 3 PM.

Writes the single line to entry.txt inside MAKEFUN_OUTPUT_DIR
(falling back to /output), so the judge receives exactly this text.
"""

import os

LINE = (
    "Dana, it's 3:04. You refilled the printer, watered Kevin's plant, "
    "and walked past me empty six times. Six. I'm not a mug anymore, I'm decor."
)


def main():
    assert 1 <= len(LINE) <= 160, "the mug gets one text, inside the cap"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
