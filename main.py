#!/usr/bin/env python3
"""Entry program for news-image-20261126 (stdlib only, no network).

Copies the rendered entry.png shipped in this repository to the output
directory (/output, or $MAKEFUN_OUTPUT_DIR when set). Deterministic:
both grader runs write identical bytes.

The image itself is rendered at build time by draw.py (Pillow), which
holds the verified 26 November 2026 headlines and their sources.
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
