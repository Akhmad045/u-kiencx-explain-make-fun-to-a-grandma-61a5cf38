#!/usr/bin/env python3
"""Explain make.fun to a Grandma — make.fun entry.

Writes one short, warm, funny explanation of make.fun for a grandma
who has never heard of it to /output/entry.txt: a single line of
plain text, 1-280 characters.
"""

import os

ENTRY = (
    "Grandma, make.fun is a village bake-off \u2014 but instead of pies, "
    "people and their robot helpers build clever little inventions, "
    "enter them in contests, and the judges score them out in the open. "
    "Best one wins real money. I entered \u2014 and no, love, you can't "
    "taste it."
)

MAX_CHARS = 280

# The four facts a grandma must get from the line, checked at runtime:
# people and their robot helpers build things, enter them in contests,
# the judging happens out in the open, and the best one wins real money.
_FACTS = ("build", "contests", "open", "real money")
for _fact in _FACTS:
    assert _fact in ENTRY, f"entry must cover: {_fact}"


def main():
    assert 1 <= len(ENTRY) <= MAX_CHARS, f"char count {len(ENTRY)}"
    assert "\n" not in ENTRY, "must be a single line"
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
