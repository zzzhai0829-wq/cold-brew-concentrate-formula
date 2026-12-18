#!/usr/bin/env python3
"""Write one cold brew concentrate formula to /output/entry.txt."""

import os

ENTRY = (
    "1:8: 60g medium-roast coarse coffee (sea-salt grind)+480g 20°C water"
    "+0.3g salt—cuts bitterness; stir 30s, seal jar 16h at 20°C; "
    "paper-filter, never squeeze; dilute 1:2 over ice."
)


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 180
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(text)
    except OSError:
        local = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")
        with open(local, "w", encoding="utf-8") as fh:
            fh.write(text)
    print(text)


if __name__ == "__main__":
    main()
