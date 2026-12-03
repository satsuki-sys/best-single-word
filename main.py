"""The Easiest Bounty in the World — say one word.

Writes exactly one word to /output/entry.txt. Deterministic, stdlib only,
no network, no secrets. The word is chosen in the source below.
"""

import os

WORD = "defenestration"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(WORD)


if __name__ == "__main__":
    main()
