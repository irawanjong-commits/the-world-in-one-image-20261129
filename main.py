#!/usr/bin/env python3
"""Entry program: copy the bundled entry.png to the output directory.

The image itself is drawn by draw.py (kept in this repository as the
source that produced entry.png). The harness runs this program twice
with no network; both runs must write the same bytes, and a straight
file copy does exactly that.
"""
import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    shutil.copyfile(SRC, os.path.join(out_dir, "entry.png"))


if __name__ == "__main__":
    main()
