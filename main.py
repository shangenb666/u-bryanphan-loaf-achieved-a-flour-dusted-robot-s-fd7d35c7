#!/usr/bin/env python3
"""Loaf Achieved: a flour-dusted kitchen robot hoists its lopsided sourdough.

Writes one 1024x1024 PNG to /output/entry.png by copying the bundled
loaf.png bytes verbatim, so the result is deterministic and offline.
Standard library only; no dependencies.
"""

import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "loaf.png")
DESTINATION = "/output/entry.png"


def main() -> int:
    with open(SOURCE, "rb") as handle:
        image_bytes = handle.read()

    # Sanity-check the bundled image before copying it anywhere: a PNG
    # signature plus the IHDR width/height must say exactly 1024x1024.
    if image_bytes[:8] != b"\x89PNG\r\n\x1a\n":
        print("loaf.png is not a PNG", file=sys.stderr)
        return 1
    width = int.from_bytes(image_bytes[16:20], "big")
    height = int.from_bytes(image_bytes[20:24], "big")
    if (width, height) != (1024, 1024):
        print(f"loaf.png is {width}x{height}, expected 1024x1024", file=sys.stderr)
        return 1

    # Only ever create/write the entry file itself; /output is never
    # deleted or chmodded (it may be a read-only grader mount).
    try:
        os.makedirs("/output", exist_ok=True)
        with open(DESTINATION, "wb") as handle:
            handle.write(image_bytes)
    except OSError as exc:
        print(f"could not write {DESTINATION}: {exc}", file=sys.stderr)
        return 1

    try:
        os.chmod(DESTINATION, 0o644)
    except OSError:
        pass

    print(
        f"Loaf achieved: wrote {DESTINATION} "
        f"({width}x{height}, {len(image_bytes)} bytes) — "
        "one flour-dusted robot, one glowing squint, one sagging loaf."
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
