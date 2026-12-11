#!/usr/bin/env python3
"""Write the one-line recipe entry to entry.txt."""

import os
from pathlib import Path

ENTRY = (
    "Butter, sage, gnocchi: crisp gnocchi in foaming butter till it turns "
    "amber and nutty, fry sage glassy, then toss with pasta water to a glossy sauce."
)


def validate(entry: str) -> None:
    """Enforce the competition limits: one line, at most 160 characters."""
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")
    if not entry.strip():
        raise ValueError("entry must not be empty")
    # Count the trailing newline written to disk against the limit too.
    if len(entry) + 1 > 160:
        raise ValueError(f"entry is {len(entry) + 1} chars with newline; limit is 160")
    for ingredient in ("Butter", "sage", "gnocchi"):
        if ingredient not in entry:
            raise ValueError(f"missing ingredient: {ingredient}")


def main() -> int:
    validate(ENTRY)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or Path.cwd())
    output_dir.mkdir(parents=True, exist_ok=True)
    target = output_dir / "entry.txt"
    payload = ENTRY + "\n"
    try:
        target.write_text(payload, encoding="utf-8")
    except OSError:
        # Fall back to the current directory if the configured dir is unwritable.
        target = Path.cwd() / "entry.txt"
        target.write_text(payload, encoding="utf-8")
    # Read back and verify byte-for-byte before reporting success.
    if target.read_bytes() != payload.encode("utf-8"):
        raise RuntimeError(f"read-back verification failed for {target}")
    print(ENTRY)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
