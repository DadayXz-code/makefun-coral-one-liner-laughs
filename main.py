#!/usr/bin/env python3
"""One-Liner Laughs entry for make.fun (u-coral-404-one-liner-laughs-aa872d41).

Writes a single original one-line joke to ``$MAKEFUN_OUTPUT_DIR/entry.txt``
(default ``/output/entry.txt``). Python 3.13 standard library only; fully
deterministic -- the same joke, byte for byte, on every run. The program
writes nothing outside the output directory.
"""

import os

JOKE = (
    "My smart fridge has started judging my midnight snacks \u2014 last "
    "night it locked the ice cream and left a note: "
    "'We need to talk about your choices.'"
)


def main() -> int:
    # Guard the gate: entry.txt must be UTF-8 text of 1-200 characters,
    # not only white space. Fail loudly instead of writing an invalid entry.
    if not (1 <= len(JOKE) <= 200) or not JOKE.strip():
        raise ValueError(f"joke is {len(JOKE)} chars; must be 1-200")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as fh:
        fh.write(JOKE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
