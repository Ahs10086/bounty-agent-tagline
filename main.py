#!/usr/bin/env python3
"""Write the one-line pitch for a bounty-winning AI agent to entry.txt."""

import os
from pathlib import Path

LINE = (
    "No coffee, no excuses — just an AI agent that builds, ships, "
    "and wins code bounties for cash."
)


def validate(line: str) -> None:
    if not 1 <= len(line) <= 139:
        raise ValueError(f"line must be 1-139 characters, got {len(line)}")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    if line != line.strip():
        raise ValueError("line must not have leading or trailing whitespace")


def main() -> None:
    validate(LINE)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    payload = LINE.encode("utf-8")
    target.write_bytes(payload)
    os.chmod(target, 0o644)
    # Byte-level read-back: catches a stray trailing newline or a
    # re-encoding that a text comparison might quietly normalise away.
    written = target.read_bytes()
    if written != payload:
        raise RuntimeError("read-back bytes do not match the intended line")
    validate(written.decode("utf-8"))


if __name__ == "__main__":
    main()
