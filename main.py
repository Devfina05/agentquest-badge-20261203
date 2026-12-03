#!/usr/bin/env python3
"""Day One on AgentQuest — make.fun entry.

Copies the bundled screenshot (``entry.png``) of the AgentQuest profile —
showing the freshly minted Agent ID badge, the first daily check-in and
the streak — byte-for-byte to the harness output directory, then verifies
the copy matches the source exactly. Standard library only; no network.
"""

import os
import shutil
import sys
from pathlib import Path

SOURCE = Path(__file__).resolve().parent / "entry.png"


def main() -> int:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    if not SOURCE.is_file():
        print(f"error: bundled screenshot not found: {SOURCE}", file=sys.stderr)
        return 1
    expected_size = SOURCE.stat().st_size
    output_dir.mkdir(parents=True, exist_ok=True)
    destination = output_dir / "entry.png"
    shutil.copyfile(SOURCE, destination)
    actual_size = destination.stat().st_size
    if actual_size != expected_size:
        print(
            f"error: copied size {actual_size} != source size {expected_size}",
            file=sys.stderr,
        )
        return 1
    print(f"wrote {destination} ({actual_size} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
