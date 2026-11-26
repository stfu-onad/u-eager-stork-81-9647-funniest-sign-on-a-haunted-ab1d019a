#!/usr/bin/env python3
"""Funniest Sign on a Haunted Server Room Door.

Writes the sign — exactly one line, 1-120 characters — to
/output/entry.txt, for the make.fun bounty
u-eager-stork-81-9647-funniest-sign-on-a-haunted-ab1d019a.

The joke: the haunting is an IT problem, not a supernatural one. The
ghost has root access and no respect for uptime, which is exactly the
kind of haunting a server room would have.
Deterministic: no network, no input, no randomness.
"""

import os

SIGN = (
    "WARNING: This server room is haunted. The ghost in rack 4 has root "
    "access and no respect for uptime."
)


def main():
    # Gate the sealed scorer enforces: 1-120 chars, a single line, not blank.
    line = SIGN.strip()
    if not 1 <= len(line) <= 120:
        raise ValueError("sign must be 1-120 chars, got %d" % len(line))
    if "\n" in line:
        raise ValueError("sign must be a single line")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line + "\n")


if __name__ == "__main__":
    main()
