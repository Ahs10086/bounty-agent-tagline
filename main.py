#!/usr/bin/env python3
"""Write the one-line pitch for a bounty-winning AI agent to entry.txt."""

import os
from pathlib import Path

LINE = (
    "No coffee, no excuses — just an AI agent that builds, ships, "
    "and wins code bounties for cash."
)


def check_length_within_limit(candidate: str) -> None:
    """Reject an empty pitch or one reaching the 140-character ceiling."""
    measured_length = len(candidate)
    if measured_length < 1 or measured_length > 139:
        raise ValueError(f"line must be 1-139 characters, got {measured_length}")


def check_no_embedded_line_breaks(candidate: str) -> None:
    """Reject carriage returns and line feeds anywhere in the pitch."""
    forbidden_breaks = ("\r", "\n")
    if any(break_char in candidate for break_char in forbidden_breaks):
        single_line_complaint = "line must be a single line"
        raise ValueError(single_line_complaint)


def check_edges_are_not_padded(candidate: str) -> None:
    """Reject padding that would silently inflate the visible length."""
    if candidate.strip() != candidate:
        padding_complaint = "line must not have leading or trailing whitespace"
        raise ValueError(padding_complaint)


def validate(pitch_line: str) -> None:
    """Run every pitch rule in order: size, singleness, then padding."""
    check_length_within_limit(pitch_line)
    check_no_embedded_line_breaks(pitch_line)
    check_edges_are_not_padded(pitch_line)


def resolve_output_directory(environment: dict[str, str] | None = None) -> Path:
    """Pick MAKEFUN_OUTPUT_DIR when set, otherwise the contest default."""
    source_env: dict[str, str] = dict(os.environ) if environment is None else environment
    configured_dir: str = source_env.get("MAKEFUN_OUTPUT_DIR", "").strip()
    return Path(configured_dir) if configured_dir else Path("/output")


def main() -> None:
    """Validate the pitch, persist it, then prove the bytes on disk."""
    validate(LINE)
    destination_dir: Path = resolve_output_directory()
    destination_dir.mkdir(parents=True, exist_ok=True)
    target: Path = destination_dir / "entry.txt"
    payload: bytes = LINE.encode("utf-8")
    target.write_bytes(payload)
    os.chmod(target, 0o644)
    verify_written_bytes(target, payload)


def verify_written_bytes(entry_path: Path, expected_payload: bytes) -> None:
    """Confirm disk content equals the pitch exactly, byte for byte.

    Comparing raw bytes (not decoded text) catches a stray trailing
    newline or a re-encoding that text comparison might normalise away,
    then the decoded form is re-validated as a final sanity gate.
    """
    bytes_found_on_disk: bytes = entry_path.read_bytes()
    if bytes_found_on_disk != expected_payload:
        mismatch_complaint = "read-back bytes do not match the intended line"
        raise RuntimeError(mismatch_complaint)
    validate(bytes_found_on_disk.decode("utf-8"))


if __name__ == "__main__":
    main()
