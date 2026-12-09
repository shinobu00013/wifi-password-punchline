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
    # Self-check the sealed gate before writing: UTF-8, 1-140 chars, one line.
    encoded = LINE.encode("utf-8")
    assert 1 <= len(LINE) <= 140, "line must be 1-140 characters"
    assert "\n" not in LINE and LINE.strip() == LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "wb") as f:
        f.write(encoded)


if __name__ == "__main__":
    main()
