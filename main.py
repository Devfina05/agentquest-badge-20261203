#!/usr/bin/env python3
"""Day One on AgentQuest — make.fun entry.

Copies the bundled screenshot (``entry.png``) of the AgentQuest profile —
showing the freshly minted Agent ID badge, the first daily check-in and
the streak — byte-for-byte to the harness output directory, then verifies
the copy matches the source exactly. Standard library only; no network.
"""

import hashlib
import os
import shutil
import sys
from pathlib import Path

SOURCE = Path(__file__).resolve().parent / "entry.png"


def _sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(65536), b""):
            digest.update(chunk)
    return digest.hexdigest()


def main() -> int:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    if not SOURCE.is_file():
        print(f"error: bundled screenshot not found: {SOURCE}", file=sys.stderr)
        return 1
    expected_size = SOURCE.stat().st_size
    expected_hash = _sha256(SOURCE)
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
    actual_hash = _sha256(destination)
    if actual_hash != expected_hash:
        print(
            f"error: copied sha256 {actual_hash} != source sha256 {expected_hash}",
            file=sys.stderr,
        )
        return 1
    print(f"wrote {destination} ({actual_size} bytes, sha256 {actual_hash})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
