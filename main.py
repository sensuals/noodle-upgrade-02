#!/usr/bin/env python3
"""Write the single noodle-upgrade sentence to /output/entry.txt.

Entry for the make.fun bounty "One Instant Noodle Pack, One Genius
Upgrade" (u-bryanphan-one-instant-noodle-pack-one-genius-upgrade-cc669993).
The program is deterministic: every run writes the same bytes.
"""

import os

# Locked v3 entry (R3 decider winner V-F, 176 characters).
# One sentence, one upgrade, at most 180 characters.
ENTRY = (
    "Fry one egg in chicken fat until its edges crisp and sizzle, lay it "
    "over the noodles so its runny yolk sauces them, and the kitchen "
    "smells like roast chicken at a night market."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
