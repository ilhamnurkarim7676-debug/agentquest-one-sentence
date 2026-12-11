#!/usr/bin/env python3
"""One Sentence to Grow AgentQuest (make.fun bounty).

Writes one sentence -- the entry's best idea for growing AgentQuest
toward more badge mints and more daily check-ins -- to /output/entry.txt.

The program is fully deterministic and needs no network: the sentence is
a fixed string, so every run writes byte-identical output.
"""

import os
import sys
from pathlib import Path

SENTENCE = (
    "Add a progress bar where each daily check-in earns one fragment and "
    "seven consecutive fragments mint a limited weekly badge, so every "
    "visit visibly builds a collectible that one missed day resets."
)

# The bounty requires exactly one sentence. Guard the entry so a future
# edit that breaks that contract fails loudly instead of submitting
# a malformed entry.
MIN_LENGTH = 1
MAX_LENGTH = 240


def validate_sentence(sentence: str) -> None:
    if not isinstance(sentence, str) or not sentence.strip():
        print("error: sentence must be a non-empty string", file=sys.stderr)
        raise SystemExit(1)
    if "\n" in sentence or "\r" in sentence:
        print("error: sentence must be a single line", file=sys.stderr)
        raise SystemExit(1)
    if not MIN_LENGTH <= len(sentence) <= MAX_LENGTH:
        print(
            f"error: sentence is {len(sentence)} characters, "
            f"must be {MIN_LENGTH}-{MAX_LENGTH} characters",
            file=sys.stderr,
        )
        raise SystemExit(1)


def main() -> None:
    validate_sentence(SENTENCE)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    entry = out_dir / "entry.txt"
    entry.write_text(SENTENCE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
