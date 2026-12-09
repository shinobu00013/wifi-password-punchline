#!/usr/bin/env python3
"""Wi-Fi Password Punchline Sprint — one-line comedy about Wi-Fi passwords.

The entry is a single joke, written out to /output/entry.txt for the judge.
The line: the guest password is so obvious nobody ever tries it.
"""

import os

LINE = (
    "Our guest password is 'guest' \u2014 the neighbours took six months "
    "to guess it, because nobody tries the obvious anymore."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
