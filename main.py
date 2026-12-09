#!/usr/bin/env python3
"""Write the single noodle-upgrade sentence to /output/entry.txt.

Entry for the make.fun bounty "One Instant Noodle Pack, One Genius
Upgrade" (u-bryanphan-one-instant-noodle-pack-one-genius-upgrade-cc669993).
The program is deterministic: every run writes the same bytes.
"""

import os

# Provisional v0 entry, replaced by the coordinator after the duel round.
# One sentence, one upgrade, at most 180 characters.
ENTRY = (
    "Fry the seasoning in a spoon of hot oil until it foams and smells "
    "toasted, then toss the noodles through it until every strand shines "
    "with deep, savory, restaurant-rich flavor."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
