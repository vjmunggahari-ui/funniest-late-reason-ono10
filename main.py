#!/usr/bin/env python3
"""One Line: the funniest reason I am running late today.

Writes the entry line to /output/entry.txt, falling back to
./entry.txt when /output is not writable. Stdlib only, no randomness,
no network: the same bytes on every run.
"""

import os

LINE = (
    'I put on one shoe, answered my mother\'s "quick question," '
    "and emerged three family secrets and forty minutes later."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200, len(LINE)
    assert LINE.endswith(".")
    assert "\n" not in LINE
    payload = LINE + "\n"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8", newline="\n") as f:
            f.write(payload)
    except OSError:
        path = "entry.txt"
        with open(path, "w", encoding="utf-8", newline="\n") as f:
            f.write(payload)
    # Read-back self-check: reopen the file we actually wrote and
    # confirm the bytes on disk are exactly the intended payload.
    with open(path, "rb") as f:
        on_disk = f.read()
    assert on_disk == payload.encode("utf-8"), on_disk
    print(LINE)


if __name__ == "__main__":
    main()
