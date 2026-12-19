#!/usr/bin/env python3
"""Writes one short text message: the excuse sent to the boss after oversleeping."""

import os

# The excuse, in three beats: the apology, the dream, the punchline.
OPENING = "Boss, sorry I'm 2h late: "
DREAM = "I dreamed I already went to work and dream-me killed it."
PUNCHLINE = " I woke up proud. Real me ETA 15."

MESSAGE = OPENING + DREAM + PUNCHLINE
MAX_CHARS = 180


def main():
    assert 1 <= len(MESSAGE) <= MAX_CHARS, f"the gate wants 1..{MAX_CHARS} chars"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(MESSAGE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
