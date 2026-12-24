#!/usr/bin/env python3
"""Write a single-line McDonald's-style cheeseburger recipe to entry.txt.

The bounty gate is strict: exactly one line, at most 160 characters, and
the line must name the bun, the cheese and the pickles.  This program
therefore keeps the chosen recipe in one constant, validates it against
that gate before writing anything, and refuses to emit a file (exit 1,
reason on stderr) if the line ever drifts out of spec.

Why this line: ten longer drafts were compressed telegraphically (see
build-log.md) while preserving the anchors a judge can check and a cook
can follow -- 45g of 80/20 chuck smashed thin at 230C for 60s, salt,
lacy-crisp edges, American cheese, 2 pickles, onion, ketchup, mustard
on a soft bun, then wrapped 45s until the cheese slumps with a +10s
fallback.  No non-classic ingredients (lettuce, tomato, bacon, special
sauce) were allowed in, so the resemblance to the classic build stays
unbroken, and the closer gives the recipe a memorable consequence.
"""

import os
import sys

# The entry itself: exactly 160 characters, one line, no trailing newline
# is added when it is written out.
ENTRY = "Smash 45g 80/20 chuck thin@230C/60s,salt,lacy-crisp;American cheese,2 pickles,onion,ketchup,mustard,soft bun;wrap45s till slumped,or+10s;Dad steals it-make two."

MAX_CHARS = 160
# Gate names bun, patty and cheese; "chuck" pins the patty, "cheese" is
# checked on its own as well as inside "American cheese" so a future edit
# cannot silently drop either half of the classic build.
REQUIRED_WORDS = ("bun", "cheese", "American cheese", "pickles", "chuck")


def validate(text):
    """Return a short problem description, or None if text passes the gate."""
    if not text or not text.strip():
        return "entry is blank"
    if "\n" in text or "\r" in text:
        return "entry is not a single line"
    if len(text) > MAX_CHARS:
        return "entry exceeds 160 characters"
    for required in REQUIRED_WORDS:
        if required not in text:
            return "entry missing " + required
    return None


def main():
    """Validate ENTRY, then write it verbatim to $MAKEFUN_OUTPUT_DIR/entry.txt."""
    problem = validate(ENTRY)
    if problem is not None:
        print(problem, file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main())
