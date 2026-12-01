#!/usr/bin/env python3
"""Release Notes From Real Life — one brutally honest changelog line.

Writes a single changelog entry (1-160 UTF-8 characters) for an everyday
habit / minor life bug to /output/entry.txt. Pure standard library.
"""

import os

ENTRY = (
    "v4.2.0: The 3 a.m. wake-up is not a bug - it is the only hour "
    "nobody needs anything from me. Status: WONTFIX."
)


def main() -> None:
    text = ENTRY.strip()
    if not (1 <= len(text) <= 160):
        raise SystemExit(
            "entry must be 1-160 characters, got %d" % len(text)
        )
    if not text.strip():
        raise SystemExit("entry must not be only whitespace")
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
