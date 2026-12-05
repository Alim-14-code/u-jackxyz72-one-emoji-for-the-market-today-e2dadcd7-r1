#!/usr/bin/env python3
"""One Emoji for the Market Today — 5 Dec 2026.

The market crashed hard: BTC -17% in 24h to ~$42,300, ETH -17.6% to ~$1,285.
One word for a day like that: bloodbath. One emoji, nothing else.
"""

import os

EMOJI = "\U0001fa78"  # 🩸 BLOOD — a bloodbath day, not just a red day

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(EMOJI)


if __name__ == "__main__":
    main()
