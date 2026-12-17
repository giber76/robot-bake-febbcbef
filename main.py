"""Proud of the droopy end.

A tiny flour-dusted kitchen robot stands on tiptoe on a stool,
chef hat slipping, one foot skidding in the flour, beaming as it
holds up a sourdough loaf nearly its own size. The loaf ballooned
at one end and droops, pinched and deflated, at the other. The
robot has noticed none of this. It is, by its own account, perfect.
"""

import os
import shutil
import sys


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    picture = os.path.join(here, "entry.png")
    if not os.path.isfile(picture):
        picture = os.path.join(os.getcwd(), "entry.png")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    shutil.copyfile(picture, os.path.join(out_dir, "entry.png"))
    return 0


if __name__ == "__main__":
    sys.exit(main())
