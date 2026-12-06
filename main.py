#!/usr/bin/env python3
"""Copy the pre-drawn front page to the output directory.

The image (entry.png) is drawn locally and shipped in this repository;
this program only copies it, using the standard library, so its two runs
always write the same bytes.
"""
import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    # entry.png is the whole image; nothing else is read or written.
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(SRC, dst)


if __name__ == "__main__":
    main()
