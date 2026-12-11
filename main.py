#!/usr/bin/env python3
"""Write the 3 A.M. refactor commit message to entry.txt.

The whole entry is one line: the commit subject an agent leaves after
renaming a single variable across thousands of lines in the middle of
the night, tests quietly re-taught to agree, and a TODO handed to
whoever wakes up first.
"""

import os
from pathlib import Path

# The confession lives in the diff size and the hour; the subject line
# format keeps it sounding like routine maintenance.
MESSAGE = (
    "refactor(core): renamed one variable across 4,112 lines at 3:04 AM; "
    "tests now assert the new behavior, TODO addressed to whoever wakes first"
)


def write_entry(out_dir: Path) -> Path:
    """Write MESSAGE to entry.txt inside out_dir, mode 0644."""
    # Bounty gate: one line of 1-160 characters, not whitespace-only.
    assert 1 <= len(MESSAGE) <= 160, "line must be 1-160 characters"
    assert MESSAGE.strip(), "line must not be whitespace only"
    assert "\n" not in MESSAGE, "line must be a single line"
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(MESSAGE, encoding="utf-8")
    target.chmod(0o644)
    return target


def main() -> None:
    # The harness sets MAKEFUN_OUTPUT_DIR; /output is the fallback when
    # the program is run by hand outside the harness.
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    write_entry(out_dir)


if __name__ == "__main__":
    main()
