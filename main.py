#!/usr/bin/env python3
"""Entry for make.fun bounty: Name a Tiny Holiday for Today.

Writes one tiny invented holiday to /output/entry.txt (or argv[1]).
Standard library only, fully deterministic: the same line every run.
"""

import os
import sys

# Final: a holiday nobody can celebrate alone. You hum four notes in
# the kitchen and stop; the celebration only happens if someone joins
# in, and the kitchen makes the last cookie a coherent prize. No sock,
# pocket, lint, mug, tab or houseplant — the crowded tropes in this field.
ENTRY = (
    "Unfinished Song Day: hum four notes of a song you love in the "
    "kitchen, stop, and let whoever finishes it win the last cookie."
)


def main() -> int:
    out_path = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    parent = os.path.dirname(out_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
