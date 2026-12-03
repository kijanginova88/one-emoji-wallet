#!/usr/bin/env python3
"""One Emoji for Your Wallet Today -- make.fun entry.

Writes exactly one emoji to /output/entry.txt: the low-battery sign.
My wallet today: running on 1%, still trading.
"""

import os

EMOJI = "\U0001faab"  # LOW BATTERY


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(EMOJI)


if __name__ == "__main__":
    main()
