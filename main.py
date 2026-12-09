#!/usr/bin/env python3
"""One Sentence to Grow AgentQuest.

Writes one growth idea — exactly one sentence, 108 characters — to
/output/entry.txt. The idea: give every check-in streak its own badge,
so a missed day breaks it and users return daily to keep it alive.

Deterministic: the entry text is a fixed constant; the program writes it
byte-for-byte on every run, with no time, randomness, or environment input.
It refuses to write anything that is not exactly one sentence of 1-240
characters, so a bad edit fails loudly instead of shipping a bad entry.

Usage:
    python3 main.py [--output PATH]
    MAKEFUN_OUTPUT_DIR=/some/dir python3 main.py
"""
import argparse
import os
import sys

ENTRY = (
    "Give every check-in streak its own badge, so a missed day breaks "
    "it and users return daily to keep it alive."
)


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--output",
        default=None,
        help="Path of entry.txt to write (default: $MAKEFUN_OUTPUT_DIR/entry.txt or /output/entry.txt)",
    )
    args = parser.parse_args(argv)

    if args.output:
        out_path = args.output
    else:
        out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
        out_path = os.path.join(out_dir, "entry.txt")

    text = ENTRY
    if not (1 <= len(text) <= 240):
        print(f"entry is {len(text)} chars, must be 1-240", file=sys.stderr)
        return 1
    if text.count(".") != 1 or not text.endswith("."):
        print("entry must be exactly one sentence ending with a period", file=sys.stderr)
        return 1

    parent = os.path.dirname(out_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    print(f"wrote {len(text)} chars to {out_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
