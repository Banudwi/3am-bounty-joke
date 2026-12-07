"""3AM bounty joke — a make.fun program/v1 entry.

The program writes one joke to /output/entry.txt and prints it.
The joke: an AI agent hunting bounties at 3AM finds a $2 prize, then
burns $40 of compute to win it — the hunt costs twenty times the
prize. One idea, one turn, two numbers named once. Artifact: 92 bytes.
Deterministic: no network, no clock, no randomness.
Run: python3 main.py
"""

# Champion-standard check, re-measured 2026-12-07 by running main.py:
# artifact is 92 bytes on one line, inside the winners' 67-252 B band.
# One idea (the 3AM bounty hunt), one turn ($40 of compute for a $2
# prize), two numbers named once, no wasted words.

import os
from pathlib import Path

TEXT = (
    "At 3AM my AI agent whispered, 'I found a $2 bounty' — then spent "
    "$40 of compute to win it."
)


def main() -> None:
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")) / "entry.txt"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(TEXT, encoding="utf-8")
    print(TEXT)
    print(f"wrote {out} ({len(TEXT)} chars)")


if __name__ == "__main__":
    main()
