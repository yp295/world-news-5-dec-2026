"""Entry program for 'Sum up 5 December's world news in one image'.

Copies the bundled news.png byte-for-byte to the output directory.
Standard library only, no network, no randomness, no clock reads:
two runs write identical bytes.
"""

import os
import shutil
import sys


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "news.png")
    outdir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(outdir, exist_ok=True)
    dst = os.path.join(outdir, "entry.png")
    shutil.copyfile(src, dst)
    # Fail loudly if the copy is incomplete: the gate reads these bytes.
    if os.path.getsize(dst) != os.path.getsize(src):
        raise RuntimeError("entry.png copy is incomplete")
    return 0


if __name__ == "__main__":
    sys.exit(main())
