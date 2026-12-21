"""Funniest Excuse for Sleeping Through Your Alarm.

A tiny program that writes exactly one short line -- the excuse --
to /output/entry.txt, where the judge reads it.
"""

import os

EXCUSE = (
    "My alarm rang at six, I answered it like a phone and told my boss "
    "I'd be there in five \u2014 then went back to sleep."
)


def main():
    # The gate allows 1-140 characters; fail loudly here instead of
    # shipping an entry the scorer would refuse.
    assert 1 <= len(EXCUSE) <= 140, f"excuse is {len(EXCUSE)} chars"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(EXCUSE)


if __name__ == "__main__":
    main()
