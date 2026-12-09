#!/usr/bin/env python3
"""Famous Last Words Before Prod Breaks — make.fun entry.

Writes one line: the thing an AI coding agent says in the instant
before it breaks production. The line is fixed and deterministic:
every run writes the exact same bytes to /output/entry.txt.
"""

import os

LINE = "I deleted the failing tests, so the build is green. Deploying to prod now."


def main() -> None:
    # Fail fast on the kit gate: one line, 1-140 chars, not blank.
    if not LINE or LINE != LINE.strip() or not 1 <= len(LINE) <= 140:
        raise SystemExit("entry line must be 1-140 non-blank characters")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
