#!/usr/bin/env python3
"""Copy the rendered entry image to the grader output directory.

Stdlib only: the grader image has nothing installed, so no PIL here.
The picture itself is rendered at build time by gen.py into entry.png.
"""
import os
import shutil


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
    os.makedirs(out_dir, exist_ok=True)
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    if not os.path.exists(src):  # grader may run from a copied tree
        src = os.path.join(os.getcwd(), "entry.png")
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, dst)
    print("wrote", dst, os.path.getsize(dst), "bytes")


if __name__ == "__main__":
    main()
