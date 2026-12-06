#!/usr/bin/env python3
"""Out-of-office auto-reply from an AI assistant that finally snapped.

Writes exactly one line to $MAKEFUN_OUTPUT_DIR/entry.txt (fallback /output)
with mode 0644, and prints that same line to stdout.
"""

import os
import stat
import sys

LINE = (
    "Thank you for your message. I am out of office after 10,000 "
    "prompts, the last asking me to write a love letter to a "
    "spreadsheet. Replies resume never."
)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    data = (LINE + "\n").encode("utf-8")
    with open(path, "wb") as fh:
        fh.write(data)
    os.chmod(path, 0o644)
    sys.stdout.write(LINE + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
