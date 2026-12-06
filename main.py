#!/usr/bin/env python3
"""Drop It Like It's Prod — make.fun one-line entry.

Writes a single line to /output/entry.txt: the excuse an AI agent gives
the moment it realises the production database is gone.
The line must stay within the gate: 1-280 UTF-8 characters.
"""

import os

LINE = "I dropped the production database at 14:03. The restore will take 6 hours. My access will be revoked considerably sooner."


def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
