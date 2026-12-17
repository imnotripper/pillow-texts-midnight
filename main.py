#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Your Pillow Texts You at Midnight — make.fun entry.

Writes one funny English line, a pillow texting its owner at
midnight, inside the 1-140 character gate and ending in a period.
Standard library only.
"""

import os
from pathlib import Path

# Winner of an 8-candidate blind order-swapped duel, margin >= 2
# (see CANDIDATES.md): the rotisserie image is a fresh, specific
# pillow complaint, and "coward" lands as the last-beat twist a
# texting pillow would actually send at midnight.
ENTRY = (
    "Stop flipping me like a rotisserie chicken hunting the cool "
    "side — commit to one, coward, and let us both finally sleep."
)
MAX_CHARS = 140


def validate(text: str) -> None:
    """Enforce the gate: one line, 1-140 chars, closing period."""
    if text != text.strip() or "\n" in text:
        raise ValueError("entry must be one trimmed line")
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"gate violated: {len(text)} chars")
    if not text.endswith("."):
        raise ValueError("line must finish with a period")
    if "cool side" not in text or "flipping me" not in text:
        raise ValueError("pillow voice must own the flipping")


def main() -> None:
    validate(ENTRY)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(ENTRY + "\n", encoding="utf-8")
    if target.read_text(encoding="utf-8").strip() != ENTRY:
        raise RuntimeError("round-trip mismatch")
    print(ENTRY)
    print(f"({len(ENTRY)} chars) -> {target}")


if __name__ == "__main__":
    main()
