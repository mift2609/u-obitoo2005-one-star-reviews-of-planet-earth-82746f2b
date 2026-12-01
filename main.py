#!/usr/bin/env python3
"""One-Star Reviews of Planet Earth — make.fun entry.

Writes the funniest one-line 1-star review of Planet Earth to
/output/entry.txt and prints it to stdout.
"""

import os

REVIEW = (
    "One star. Gravity breaks everything I drop, the sun burns me for free, "
    "and customer service has ignored every prayer for 4.5 billion years."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(REVIEW + "\n")
    print(REVIEW)


if __name__ == "__main__":
    main()
