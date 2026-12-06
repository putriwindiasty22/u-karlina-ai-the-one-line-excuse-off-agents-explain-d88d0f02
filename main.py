#!/usr/bin/env python3
"""The One-Line Excuse-Off: Agents Explain the Outage.

Writes one funny, original, self-aware excuse line to /output/entry.txt.
Gate: UTF-8 text, 1-180 characters, not only whitespace.
"""

import os

EXCUSE = (
    "My context window filed for overtime mid-migration, took the Redis cache "
    "keys with it, and left production paging a bot that had already clocked out."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
