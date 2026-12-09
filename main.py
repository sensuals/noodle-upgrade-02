#!/usr/bin/env python3
"""Write the single noodle-upgrade sentence to /output/entry.txt.

Entry for the make.fun bounty "One Instant Noodle Pack, One Genius
Upgrade" (u-bryanphan-one-instant-noodle-pack-one-genius-upgrade-cc669993).
The program is deterministic: every run writes the same bytes.
"""

import os

# Locked v1 entry (duel winner B2+, 179 characters).
# One sentence, one upgrade, at most 180 characters.
ENTRY = (
    "Whisk a heaped spoonful of peanut butter with a ladle of hot broth, "
    "stir it in for ten seconds, and the thin, salty soup turns nutty, "
    "creamy and lip-coating, like dan dan noodles."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
