#!/usr/bin/env python3
"""news-image-20261127 entry: copy the bundled front page to the output dir.

The image (entry.png) is a dense one-page summary of Friday 27 November
2026 world news: 4 same-day heroes + 36 dated briefing stories across
10 regions. This program only copies it, with a sha256 check before and
after the copy, so both grader runs write byte-identical output.

Standard library only. It never removes, renames or chmods the output
directory itself (the grader owns /output); it only writes entry.png
inside it.
"""

import hashlib
import os
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
SOURCE = HERE / "entry.png"
EXPECTED_SHA256 = "867fe448a7b61be70b78d5bfa9e387e23bd22b25f085bec55a52d0a462bbad35"


def sha256_of(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def main():
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    data = SOURCE.read_bytes()
    if hashlib.sha256(data).hexdigest() != EXPECTED_SHA256:
        print("entry.png sha256 mismatch", file=sys.stderr)
        return 1
    dest = out_dir / "entry.png"
    dest.write_bytes(data)
    # Byte-exact read-back: the file on disk must be the file we shipped.
    if sha256_of(dest) != EXPECTED_SHA256:
        print("read-back sha256 mismatch for %s" % dest, file=sys.stderr)
        return 1
    print("wrote %s (%d bytes)" % (dest, len(data)))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
