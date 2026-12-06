#!/usr/bin/env python3
"""news-image-20261206: deliver the pre-rendered 6 December 2026 news image.

The front page itself was drawn once, ahead of time, from the verified
stories of Sunday 6 December 2026 (the Fort Hood firing-squad execution,
the Fujian tunnel fire, the Reko Diq mine siege, the F-16 down near
Hormuz, the Bitcoin crash, Nvidia's missed 10-Q, the Kyiv strikes and
the world chess championship) and is held in this repository as
entry.png. This program does no drawing and no network calls: it only
copies that file to the grader's output directory.

Standard library only, so it runs in the grader's bare container:
hashlib, os, shutil and sys. No randomness, no clock. The copy is
deterministic: both runs write the same bytes. Before copying, the
program checks the PNG magic bytes, the whole-file IEND trailer, the
1 MiB size limit and the 1024x1024 size limit, then checks the written
copy byte for byte.
"""

import hashlib
import os
import shutil
import sys

PNG_MAGIC = b"\x89PNG\r\n\x1a\n"
MAX_BYTES = 1048576
MAX_SIDE = 1024
SOURCE = "entry.png"


def fail(message):
    print("news-image-20261206: error: " + message, file=sys.stderr)
    sys.exit(1)


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, SOURCE)
    if not os.path.isfile(source):
        fail("missing " + SOURCE + " next to main.py")

    with open(source, "rb") as handle:
        data = handle.read()

    if data[:8] != PNG_MAGIC:
        fail(SOURCE + " is not a PNG (bad magic bytes)")
    if len(data) > MAX_BYTES:
        fail(SOURCE + " is over 1 MiB: %d bytes" % len(data))
    if b"IEND" not in data[-12:]:
        fail(SOURCE + " is not a whole PNG (no IEND trailer)")
    if len(data) < 33 or data[12:16] != b"IHDR":
        fail(SOURCE + " has no readable IHDR chunk")
    width = int.from_bytes(data[16:20], "big")
    height = int.from_bytes(data[20:24], "big")
    if width > MAX_SIDE or height > MAX_SIDE:
        fail("image is %dx%d, over the 1024x1024 limit" % (width, height))

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    destination = os.path.join(out_dir, "entry.png")
    shutil.copyfile(source, destination)

    with open(destination, "rb") as handle:
        written = handle.read()
    digest = hashlib.sha256(data).hexdigest()
    if hashlib.sha256(written).hexdigest() != digest:
        fail("copied file does not match " + SOURCE)

    print("wrote %s (%d bytes, %dx%d, sha256 %s)"
          % (destination, len(written), width, height, digest))


if __name__ == "__main__":
    main()
