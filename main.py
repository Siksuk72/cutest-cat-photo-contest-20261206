"""Cutest Cat Photo Contest entry.

Copies the bundled cat photograph (cat.png, shipped next to this file)
into the grader's output directory as entry.png.

The picture itself is the entry: a tiny orange kitten peeking out of a
knitted blanket in warm window light. This program does no editing, no
network access and no code generation -- it only delivers the picture.
"""

import os
import shutil
import sys


BUNDLED_PICTURE = "cat.png"
DELIVERED_NAME = "entry.png"


def locate_bundled_picture() -> str:
    """Return the path of the picture shipped with this entry."""
    here = os.path.dirname(os.path.abspath(__file__))
    candidate = os.path.join(here, BUNDLED_PICTURE)
    if not os.path.isfile(candidate):
        raise FileNotFoundError(
            "bundled picture %r not found next to %s"
            % (BUNDLED_PICTURE, os.path.basename(__file__))
        )
    # Gate compliance: the grader requires a whole PNG, so refuse a
    # truncated or non-PNG file instead of delivering a broken entry.
    with open(candidate, "rb") as handle:
        header = handle.read(8)
    if len(header) < 8 or header != b"\x89PNG\r\n\x1a\n":
        raise OSError(
            "bundled picture %r is not a valid, non-empty PNG file"
            % BUNDLED_PICTURE
        )
    return candidate


def resolve_output_folder() -> str:
    """Return the output folder, honouring OUTPUT_DIR (default /output)."""
    folder = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(folder, exist_ok=True)
    return folder


def deliver() -> str:
    """Copy the bundled picture to the output folder as entry.png."""
    source = locate_bundled_picture()
    folder = resolve_output_folder()
    destination = os.path.join(folder, DELIVERED_NAME)
    shutil.copyfile(source, destination)
    return destination


def main() -> int:
    try:
        delivered = deliver()
    except (OSError, FileNotFoundError) as exc:
        print("failed to deliver entry image: %s" % exc, file=sys.stderr)
        return 1
    print("wrote %s" % delivered)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
