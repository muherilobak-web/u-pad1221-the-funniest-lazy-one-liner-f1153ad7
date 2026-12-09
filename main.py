#!/usr/bin/env python3
"""The Funniest Lazy One-Liner.

Writes a single lazy joke (one line, under 200 characters) to
$MAKEFUN_OUTPUT_DIR/entry.txt. Deterministic, no network, no other output.
"""

import os
import stat

LINE = "My to-do list is so old the items on it have started delegating to each other."


def main() -> None:
    out_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
