"""Entry program for make.fun bounty news-image-20261203.

Sums up Thursday 3 December 2026's world news in one image: a 2x2 front
page (header "WORLD NEWS - THURSDAY 3 DECEMBER 2026") with four labelled
panels - Warren Buffett dies at 96, Kim Jong Un's state visit to China,
Russian drone strikes on Kyiv, and the tsunami warning off Alaska.

The program copies the bundled image (entry.png, in this repository) to
the output directory as entry.png. Standard library only, no network,
deterministic: every run writes the same bytes.

Usage:
    MAKEFUN_OUTPUT_DIR=out python3 main.py
"""

import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "entry.png")


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    dest = os.path.join(out_dir, "entry.png")
    shutil.copyfile(SOURCE, dest)
    # Gate: chmod only the file we wrote, never the output directory
    # itself - chmod on the grader's output dir fails with EPERM.
    os.chmod(dest, 0o644)
    return 0


if __name__ == "__main__":
    sys.exit(main())
