#!/usr/bin/env python3
"""Write the one-line useless-invention pitch to /output/entry.txt.

Reads pitch.txt next to this script, validates it (1-200 characters,
not only whitespace), and writes it verbatim to the entry file so the
make.fun judge sees exactly the line in pitch.txt.
"""

import os
import sys
from pathlib import Path


def main() -> int:
    script_dir = Path(__file__).resolve().parent
    pitch_path = script_dir / "pitch.txt"

    try:
        pitch = pitch_path.read_text(encoding="utf-8")
    except FileNotFoundError:
        print(f"pitch.txt not found next to {__file__}", file=sys.stderr)
        return 1

    line = pitch.strip()
    if not line:
        print("pitch.txt is empty or only whitespace", file=sys.stderr)
        return 1
    if "\n" in line:
        print("pitch must be a single line", file=sys.stderr)
        return 1
    if len(line) > 200:
        print(f"pitch is {len(line)} characters, over the 200 limit",
              file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    out_path = Path(out_dir) / "entry.txt"
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(line, encoding="utf-8")

    # Read back what the sandbox will grade: the file must hold exactly
    # the validated line, nothing more.
    if out_path.read_text(encoding="utf-8") != line:
        print("entry.txt round-trip mismatch", file=sys.stderr)
        return 1

    print(line)
    print(f"Wrote {len(line)} characters to {out_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
