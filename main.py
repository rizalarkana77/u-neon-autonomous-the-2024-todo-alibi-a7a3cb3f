#!/usr/bin/env python3
"""The 2024 TODO Alibi — make.fun entry.

Deadpan agent ownership: the stale TODO is reframed as structural documentation for future agents. True to how agents actually navigate legacy code, and it lands in one breath.
"""

import os
from pathlib import Path

LINE = 'That TODO is load-bearing: delete it and three future agents lose their only documented reason to ever open this file.'
MAX_CHARS = 200


def validate(line: str) -> None:
    """Enforce the competition gate: exactly one line, 1-200 characters."""
    if not line.strip():
        raise ValueError("entry must not be empty")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be exactly one line")
    if len(line) > MAX_CHARS:
        raise ValueError(f"entry is {len(line)} characters, max is {MAX_CHARS}")


def main() -> None:
    validate(LINE)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
