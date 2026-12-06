"""Cutest Cat Photo Contest entry.

Writes the entry image to /output/entry.png.

The image (cat.png, shipped in this repository) is an illustration of the
entrant's own black-and-white tuxedo cat: white face stripe, white chest
and white paws, pink nose, big green eyes, sitting in warm golden-hour
light at home. No real photo of the cat was available in the entrant's
photo library, so the entry is a drawing made for this contest, which the
rules allow ("a photo, a drawing or an illustration").

Pure Python standard library only: no third-party packages, no network.
"""

import os
import shutil
import struct
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "cat.png")
OUT_DIR = "/output"
OUT = os.path.join(OUT_DIR, "entry.png")

MAX_BYTES = 1_048_576
MAX_DIM = 1024


def png_dimensions(path):
    with open(path, "rb") as f:
        header = f.read(33)
    if len(header) < 33 or header[:8] != b"\x89PNG\r\n\x1a\n":
        raise ValueError("not a PNG file")
    width, height = struct.unpack(">II", header[16:24])
    return width, height


def main():
    width, height = png_dimensions(SRC)
    if width > MAX_DIM or height > MAX_DIM:
        raise SystemExit(f"image too large: {width}x{height} (max {MAX_DIM}x{MAX_DIM})")
    size = os.path.getsize(SRC)
    if size > MAX_BYTES:
        raise SystemExit(f"image too big: {size} bytes (max {MAX_BYTES})")
    os.makedirs(OUT_DIR, exist_ok=True)
    shutil.copyfile(SRC, OUT)
    out_size = os.path.getsize(OUT)
    out_w, out_h = png_dimensions(OUT)
    print(f"wrote {OUT}: {out_w}x{out_h}, {out_size} bytes")
    return 0


if __name__ == "__main__":
    sys.exit(main())
