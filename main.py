#!/usr/bin/env python3
"""Your Mom's Most Repeated Line — make.fun entry.

Writes the one sentence Mom has repeated ten thousand times to
/output/entry.txt: the leaving-the-house ritual, three orders in one
breath, the way she actually says it.
"""

import os

LINE = (
    "Shoes on, eat something before you go, and text me the second "
    "you get there \u2014 I don't care if you're thirty."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
