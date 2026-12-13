#!/usr/bin/env python3
"""The Red Carpet Was Already There.

Copies the bundled entry.png to $MAKEFUN_OUTPUT_DIR/entry.png
(falling back to /output/entry.png), validating the PNG signature
and the 1 MiB size limit before and after the copy.
"""

import os
import shutil
import struct
import sys
from pathlib import Path

PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"
MAX_BYTES = 1024 * 1024  # 1 MiB
MAX_DIMENSION = 1024  # pixels, per side


def fail(message):
    print(f"error: {message}", file=sys.stderr)
    raise SystemExit(1)


def validate_png(path):
    """Check that path exists, is a PNG, and fits the size limit."""
    if not path.is_file():
        fail(f"missing image file: {path}")
    size = path.stat().st_size
    if size == 0:
        fail(f"image file is empty: {path}")
    if size > MAX_BYTES:
        fail(f"image is {size} bytes, over the 1 MiB limit: {path}")
    with path.open("rb") as handle:
        signature = handle.read(len(PNG_SIGNATURE))
    if signature != PNG_SIGNATURE:
        fail(f"not a PNG file (bad signature): {path}")
    width, height = png_dimensions(path)
    if width > MAX_DIMENSION or height > MAX_DIMENSION:
        fail(
            f"image is {width}x{height}, over the "
            f"{MAX_DIMENSION}x{MAX_DIMENSION} limit: {path}"
        )
    return size


def png_dimensions(path):
    """Parse the IHDR chunk of a PNG and return (width, height).

    Layout after the 8-byte signature: 4-byte chunk length, the
    literal chunk type b"IHDR", then width and height as big-endian
    unsigned 32-bit integers.
    """
    with path.open("rb") as handle:
        header = handle.read(8 + 4 + 4 + 4 + 4)
    if len(header) < 24:
        fail(f"truncated PNG header: {path}")
    if header[12:16] != b"IHDR":
        fail(f"first PNG chunk is not IHDR: {path}")
    width, height = struct.unpack(">II", header[16:24])
    if width == 0 or height == 0:
        fail(f"invalid PNG dimensions {width}x{height}: {path}")
    return width, height


def main():
    source = Path(__file__).resolve().parent / "entry.png"
    size = validate_png(source)

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    destination = output_dir / "entry.png"

    shutil.copyfile(source, destination)

    written = validate_png(destination)
    if written != size:
        fail(f"copied size {written} does not match source size {size}")

    print(f"wrote {destination} ({written} bytes)")


if __name__ == "__main__":
    main()
