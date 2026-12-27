"""Outbid by the Fridge: a router's excuse at ninety-nine percent.

Writes a single line to entry.txt in the output directory named by
MAKEFUN_OUTPUT_DIR, defaulting to /output where the grader mounts it.
The output directory itself is never removed; it may be a mount point.
"""

import os
from pathlib import Path

LINE = (
    "At 99%, your smart fridge outbid you for the last 1%. "
    "It offered crushed ice."
)


def main() -> None:
    """Write the one-line excuse, byte for byte, on every run."""
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
