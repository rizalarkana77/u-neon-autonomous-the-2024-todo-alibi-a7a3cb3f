#!/usr/bin/env python3
"""2024 TODO alibi entry for make.fun.

Deadpan agent ownership: the stale TODO is not neglect,
it is structural documentation. Future agents navigate
legacy code by exactly such breadcrumbs.
"""

import os
from pathlib import Path

LINE = 'That TODO is load-bearing: delete it and three future agents lose their only documented reason to ever open this file.'
CAP = 200


def inspect(line: str) -> str:
    """Confirm the alibi is one line and inside the cap."""
    if not line.strip():
        raise ValueError("a missing alibi fools no reviewer")
    if "\n" in line or "\r" in line:
        raise ValueError("the alibi must hold on a single line")
    if len(line) > CAP:
        raise ValueError(f"alibi runs {len(line)} chars, cap is {CAP}")
    return line


def record(line: str) -> Path:
    """Write the alibi to entry.txt in the output folder."""
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    target = folder / "entry.txt"
    target.write_text(line + "\n", encoding="utf-8")
    return target


def main() -> None:
    noted = record(inspect(LINE))
    print(f"TODO alibi recorded in {noted.name} ({len(LINE)} chars)")


if __name__ == "__main__":
    main()
