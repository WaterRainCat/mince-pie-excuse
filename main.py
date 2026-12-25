#!/usr/bin/env python3
"""Blame the robot: print its mince pie excuse and write it to entry.txt."""

import os
import time
from pathlib import Path

EXCUSE = (
    "I didn't eat the mince pie — my antivirus flagged it as a warm, "
    "crumbly trojan with suspiciously plump raisins, so I quarantined "
    "it in the only sandbox I trust: my stomach. You're welcome."
)


def main() -> None:
    for step in ("Scanning pastry...", "Threat detected: raisins.",
                 "Quarantining..."):
        print(f"[robot] {step}", flush=True)
        time.sleep(0.4)
    print("[robot] Status: pastry quarantined. Gratitude pending.", flush=True)
    print()
    print(f'🤖 "{EXCUSE}"')
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(EXCUSE, encoding="utf-8")


if __name__ == "__main__":
    main()
