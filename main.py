#!/usr/bin/env python3
"""Write the single noodle-upgrade sentence to /output/entry.txt.

Entry for the make.fun bounty "One Instant Noodle Pack, One Genius
Upgrade" (u-bryanphan-one-instant-noodle-pack-one-genius-upgrade-cc669993).
The program is deterministic: every run writes the same bytes.
"""

import os

# Locked v2 entry (R2 decider winner R2-01, 166 characters).
# One sentence, one upgrade, at most 180 characters.
ENTRY = (
    "Whisk one yolk with a tablespoon of mayo off the heat for 30 seconds "
    "until the watery broth turns opaque and rich enough to leave a trail "
    "on the spoon, like tonkotsu."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
