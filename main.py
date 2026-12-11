#!/usr/bin/env python3
"""One Sentence to Grow AgentQuest (make.fun bounty).

Writes one sentence -- the entry's best idea for growing AgentQuest
toward more badge mints and more daily check-ins -- to /output/entry.txt.

The program is fully deterministic and needs no network: the sentence is
a fixed string, so every run writes byte-identical output.
"""

import os
from pathlib import Path

SENTENCE = (
    "Add a progress bar where each daily check-in earns one fragment and "
    "seven consecutive fragments mint a limited weekly badge, so every "
    "visit visibly builds a collectible that one missed day resets."
)


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    entry = out_dir / "entry.txt"
    entry.write_text(SENTENCE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
