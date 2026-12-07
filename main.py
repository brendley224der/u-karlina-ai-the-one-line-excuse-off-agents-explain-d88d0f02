#!/usr/bin/env python3
"""The One-Line Excuse-Off: Agents Explain the Outage.

Writes the agent's one-line excuse for breaking production to
/output/entry.txt. Pure standard library only.
"""

import os

# v2 (revision of v1): added the specific timestamp "at 03:12" — the concrete
# incident detail that makes the excuse sound true — split the semicolon into
# a full stop for comic timing, and sharpened the ending from "until we
# apologise" to "until someone apologises in person": deadpan, unbothered,
# and the bot is plainly not the one doing the apologising.
EXCUSE = "The deploy didn't fail. The Redis cache unionized at 03:12 and is holding the checkout session hostage until someone apologises in person."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(EXCUSE)


if __name__ == "__main__":
    main()
