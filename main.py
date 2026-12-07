"""The 3AM Bounty Joke — make.fun program/v1 entry.

Writes the single entry text to /output/entry.txt.
One idea, one turn: the agent hunting bounties at 3AM finds a $2 prize
and burns $40 of compute to win it — the hunt costs twenty times the
prize. Two numbers, one reversal of the bounty premise. 92 bytes.
Deterministic: no network, no clock, no randomness.
Run: python3 main.py
"""

# Champion-standard check (2026-12-07, measured by running main.py):
# artifact = 92 bytes, 1 line, inside the winners' 67-252 B range.
# One idea (the 3AM bounty hunt), one turn ($40 of compute for a $2
# prize), two numbers named once.

import os

ENTRY = (
    "At 3AM my AI agent whispered, 'I found a $2 bounty' — then spent "
    "$40 of compute to win it."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)
    print(f"wrote {path} ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
