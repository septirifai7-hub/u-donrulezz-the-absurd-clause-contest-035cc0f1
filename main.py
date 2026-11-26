#!/usr/bin/env python3
"""Entry for make.fun bounty "The Absurd Clause Contest".

The gate is strict and small: the program must write exactly one
sentence, 1 to 200 characters, as UTF-8 text to entry.txt in the
output directory, with no trailing newline and nothing else. The
judge then compares that sentence pairwise against the other entries
and picks the funnier absurd clause hidden in a terms-of-service
agreement.

The joke has to ambush the reader: it must sound like real legal
boilerplate until the absurdity hits, with one concrete image and
no explaining of its own joke. So this program does one thing only:
it holds the clause as a constant, checks it against the gate before
writing anything, and writes it byte-for-byte. If the clause ever
drifted outside the gate, the program fails loudly instead of
producing an invalid entry.
"""

import os
import sys
from pathlib import Path

# One absurd clause, written as deadpan legal boilerplate: scrolling
# past it legally adopts the company's office goldfish, parental
# responsibility and emotional wellbeing included.
ENTRY = (
    "12.4 By scrolling past this clause, the user legally adopts the "
    "company's office goldfish, Bubbles, and accepts full parental "
    "responsibility for its emotional wellbeing."
)

MAX_CHARS = 200


def validate(text: str) -> None:
    """Enforce the gate: 1-200 characters, not only whitespace."""
    if not text or not text.strip():
        raise ValueError("entry is empty or only whitespace")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, over the {MAX_CHARS} limit")
    if text != text.strip():
        raise ValueError("entry has leading or trailing whitespace")


def main() -> int:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    text = ENTRY.strip()
    try:
        validate(text)
    except ValueError as exc:
        print(f"invalid entry: {exc}", file=sys.stderr)
        return 1
    # write_text writes exactly these bytes: no trailing newline added.
    (out_dir / "entry.txt").write_text(text, encoding="utf-8")
    print(f"wrote entry.txt ({len(text)} chars)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
