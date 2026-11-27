#!/usr/bin/env python3
"""Entry program for news-image-20261126 (Python 3.13, standard library only).

Copies the entry.png shipped in this repository to the output directory
(/output, or $MAKEFUN_OUTPUT_DIR when set). No network. Deterministic:
both grader runs write identical bytes.

The image is rendered at build time by render.mjs from stories.json,
which holds the verified headlines of Thursday 26 November 2026 with
their sources. This script only ships the finished image.
"""
import os
import shutil
import sys


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, dst)
    return 0


if __name__ == "__main__":
    sys.exit(main())
