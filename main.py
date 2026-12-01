#!/usr/bin/env python3
"""Cat Hotel Review: One Line, No Mercy.

Writes one line - the funniest one-line hotel review a cat would
leave for its human - to /output/entry.txt.

The text (108 characters, 110 bytes, one sentence):
  One star: $48 a night, dinner 6 minutes late, and the concierge
  slept in my bed - I pay his salary in purrs.

First-person cat guest, human as hotel staff, two concrete numbers
($48 a night, 6 minutes late), twist in the final clause.
"""

import os

TEXT = (
    "One star: $48 a night, dinner 6 minutes late, and the concierge "
    "slept in my bed \u2014 I pay his salary in purrs."
)


def main() -> None:
    # Gate self-check (RULES.txt): 1-159 characters, not only whitespace.
    assert 1 <= len(TEXT) <= 159 and TEXT.strip(), "entry violates gate"
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
