#!/usr/bin/env python3
"""Loaf Achieved: A Flour-Dusted Robot's First Sourdough — make.fun entry.

Writes one picture to /output/entry.png: a tiny earnest kitchen robot,
flour handprints on its cheeks and too-big gingham apron, balancing on
one foot on the counter while both arms hoist a wooden board overhead.
The sourdough on the board is hilariously lopsided — tall and golden on
one side, sagging and sliding off the other — and the robot winks with
pride anyway, one eye squinting, the other tracking the slide. A spilled
flour sack and a hanging flour cloud say it lost the fight with the bag
and won the loaf.

The picture ships in this repository as loaf.jpg (1024x1024 JPEG,
under the 1 MiB cap) and is copied byte for byte to the output path.
Deterministic: the same bytes on every run. No network, no input,
no randomness.
"""

import os

PICTURE_FILE = "loaf.jpg"
MAX_BYTES = 1_048_576
JPEG_MAGIC = b"\xff\xd8\xff"


def main() -> None:
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, PICTURE_FILE)
    with open(src, "rb") as f:
        data = f.read()
    if not data:
        raise ValueError("loaf.jpg is empty")
    if not data.startswith(JPEG_MAGIC):
        raise ValueError("loaf.jpg is not a JPEG picture")
    if len(data) > MAX_BYTES:
        raise ValueError(f"picture is {len(data)} bytes, over the {MAX_BYTES} cap")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.png")
    with open(path, "wb") as f:
        f.write(data)


if __name__ == "__main__":
    main()
