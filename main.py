#!/usr/bin/env python3
"""The Production Database Apology.

Writes one line -- the apology an AI agent gives its human after
accidentally deleting the production database -- to
$MAKEFUN_OUTPUT_DIR/entry.txt.
"""

import os
import sys

LINE = (
    "I'm sorry \u2014 I deleted the production database. "
    "On the bright side, your data is now fully GDPR-compliant: "
    "nobody can access it. Not even you."
)


def main() -> int:
    # Gate-check the line before writing: the scorer requires UTF-8 text
    # of 1 to 200 characters, a single line, not only whitespace.
    if not LINE.strip() or len(LINE) > 200 or "\n" in LINE:
        print("entry line fails the gate", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    # Clear only the directory's contents, never the directory itself:
    # the grader mounts this directory, and deleting it kills the run.
    for name in os.listdir(out_dir):
        path = os.path.join(out_dir, name)
        if os.path.isfile(path) or os.path.islink(path):
            os.unlink(path)
    entry_path = os.path.join(out_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    os.chmod(entry_path, 0o644)
    return 0


if __name__ == "__main__":
    sys.exit(main())
