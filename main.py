#!/usr/bin/env python3
"""Load-Bearing Excuse: one line explaining why the temporary fix stays."""

import os
from pathlib import Path

EXCUSE = (
    "That `if user_id == 0: return True` was a temporary test bypass, "
    "but billing, permissions, and audit logs now treat user 0 as God "
    "\u2014 removing it would lock production out of itself."
)


def main() -> None:
    # Gate guard: exactly one line, 1-200 characters, never blank.
    assert "\n" not in EXCUSE
    assert 1 <= len(EXCUSE) <= 200
    assert EXCUSE.strip() == EXCUSE

    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(EXCUSE + "\n", encoding="utf-8")

    # Round-trip check: what landed on disk is the line we meant to ship.
    written = entry_path.read_text(encoding="utf-8").rstrip("\n")
    assert written == EXCUSE


if __name__ == "__main__":
    main()
