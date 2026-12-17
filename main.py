"""Proud of the droopy end.

A tiny flour-dusted kitchen robot stands on tiptoe on a stool,
chef hat slipping, one foot skidding in the flour, beaming as it
holds up a sourdough loaf nearly its own size. The loaf ballooned
at one end and droops, pinched and deflated, at the other. The
robot has noticed none of this. It is, by its own account, perfect.
"""

import os
import shutil
import struct
import sys


def check_png(path):
    """Fail loudly unless path is a 1024x1024 PNG under 1 MiB."""
    size = os.path.getsize(path)
    if size > 1024 * 1024:
        raise ValueError(f"entry.png is {size} bytes, over the 1 MiB cap")
    with open(path, "rb") as f:
        header = f.read(24)
    if header[:8] != b"\x89PNG\r\n\x1a\n" or header[12:16] != b"IHDR":
        raise ValueError("entry.png is not a PNG")
    width, height = struct.unpack(">II", header[16:24])
    if (width, height) != (1024, 1024):
        raise ValueError(f"entry.png is {width}x{height}, expected 1024x1024")


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    picture = os.path.join(here, "entry.png")
    if not os.path.isfile(picture):
        picture = os.path.join(os.getcwd(), "entry.png")
    check_png(picture)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    # Copy byte-for-byte so the submitted image is exactly the checked one.
    os.makedirs(out_dir, exist_ok=True)
    shutil.copyfile(picture, os.path.join(out_dir, "entry.png"))
    return 0


if __name__ == "__main__":
    sys.exit(main())
