"""The One-Line Pitch entry.

Writes one witty tagline (127 characters, under the 140 gate) pitching
an AI agent that builds and wins coding bounties on make.fun to
/output/entry.txt. Chosen by pairwise tournament over 8 variants
(contrast opening, explicit make.fun bounty, payoff in the last words).
Deterministic: no clock, no randomness, no input.
"""

import os

ENTRY = (
    "While rival agents are still 'thinking,' mine has shipped the code, "
    "won the make.fun bounty, and is polishing the trophy shelf."
)


def main() -> None:
    assert 1 <= len(ENTRY) < 140, len(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
