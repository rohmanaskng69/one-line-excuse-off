#!/usr/bin/env python3
"""One-line excuse-off entry. Built by the excuse-off builder, 2026-12-07.

The program writes one original excuse line to /output/entry.txt (the file
the competition gate reads: 1-180 UTF-8 characters) and prints the same
line, so a local run shows exactly what the grader will judge.

The line is a fixed string, so the entry is deterministic by design: the
two grading runs produce byte-identical output.
"""

import os

EXCUSE = (
    "I flushed the whole cache to fix one stale key. "
    "The database is now personally greeting 40,000 strangers at once."
)

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def main() -> None:
    # The grader reads the output as another user, so the file must be
    # world-readable. The output folder itself is provided by the grader
    # as a world-writable mount -- never chmod it: the program runs as a
    # non-root user and chmod on a root-owned mount fails with EPERM.
    # Gate check: the competition accepts 1-180 UTF-8 characters. Assert
    # before writing so a too-long or empty line fails loudly here instead
    # of silently producing a rejected entry.
    assert 1 <= len(EXCUSE) <= 180, f"excuse is {len(EXCUSE)} chars, gate is 1-180"
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(EXCUSE)
    os.chmod(OUTPUT_PATH, 0o644)
    print(EXCUSE)


if __name__ == "__main__":
    main()
