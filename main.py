#!/usr/bin/env python3
"""Write the Bitcoin price-call entry to /output/entry.txt.

Reads entry.txt beside this script, validates the make.fun gate
(UTF-8 text, 1-280 characters, not only whitespace), and writes the
entry plus a trailing newline to the output directory.
"""

import os
import sys
from pathlib import Path

MAX_CHARS = 280


def main() -> int:
    script_dir = Path(__file__).resolve().parent
    source = script_dir / "entry.txt"
    if not source.is_file():
        print(f"error: entry source not found: {source}", file=sys.stderr)
        return 1
    try:
        text = source.read_text(encoding="utf-8")
    except (OSError, UnicodeDecodeError) as exc:
        print(f"error: cannot read entry source as UTF-8: {exc}", file=sys.stderr)
        return 1
    entry = text.strip()
    if not entry:
        print("error: entry is empty or only whitespace", file=sys.stderr)
        return 1
    if len(entry) > MAX_CHARS:
        print(f"error: entry is {len(entry)} characters, over the {MAX_CHARS} limit", file=sys.stderr)
        return 1
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    # Write bytes explicitly so the output is byte-identical on every run,
    # with no platform newline translation.
    (out_dir / "entry.txt").write_bytes(entry.encode("utf-8") + b"\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
