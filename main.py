#!/usr/bin/env python3
"""Session-expired one-line entry: write the line to /output/entry.txt.

The line rewrites the "your session has expired, please log in again"
notice as funny and as painful as possible: the "Remember me" box is
the one that forgot. The punchline lands on the final words.
Deterministic: the same bytes every run. Standard library only. Gate:
1 to 199 characters, one line; this entry is 155 characters, no
trailing newline.
"""
import os

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")

LINE = (
    "Your session has expired. The 'Remember me' box you ticked has "
    "forgotten you completely \u2014 please log in again and reintroduce "
    "yourself to your own account."
)


def main():
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(os.path.join(OUTPUT_DIR, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
