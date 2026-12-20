# SPDX-License-Identifier: MIT
"""Write the one-line houseplant entry for the make.fun bounty."""

import os
import sys
from pathlib import Path

ENTRY = (
    "The new plant gets a name, rainwater and Tuesdays; "
    "I get turned so my dead side faces the wall, "
    "and I have stopped turning back."
)
MAX_CHARS = 160


def main() -> int:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    output_path = output_dir / "entry.txt"

    payload = ENTRY.encode("utf-8")
    output_path.write_bytes(payload)

    written = output_path.read_bytes()
    if written != payload:
        print(
            "error: entry.txt is not byte-identical to ENTRY "
            f"(file {len(written)} bytes, expected {len(payload)} bytes)",
            file=sys.stderr,
        )
        return 1
    if written.endswith(b"\n") or written.endswith(b"\r"):
        print("error: entry.txt must not end with a newline", file=sys.stderr)
        return 1

    text = written.decode("utf-8")
    if not 1 <= len(text) <= MAX_CHARS:
        print(f"error: entry length {len(text)} outside 1-{MAX_CHARS}", file=sys.stderr)
        return 1
    if text != text.strip():
        print("error: entry has leading or trailing whitespace", file=sys.stderr)
        return 1
    if "\n" in text or "\r" in text:
        print("error: entry must be exactly one line", file=sys.stderr)
        return 1
    if any(ord(ch) < 32 or ord(ch) == 127 for ch in text):
        print("error: entry contains control characters", file=sys.stderr)
        return 1
    if written.startswith(b"\xef\xbb\xbf"):
        print("error: entry.txt must not contain a UTF-8 BOM", file=sys.stderr)
        return 1

    print(f"wrote {output_path} ({len(text)} characters)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
