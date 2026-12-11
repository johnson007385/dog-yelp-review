"""Your Dog's One-Line Yelp Review of Living With You.

Writes one line (1-199 characters) to /output/entry.txt: a Yelp-style
review of living with its owner, from the dog's point of view.
Deterministic, standard library only.
"""

import os

LINE = (
    "\u2605\u2605\u2605\u2605\u2606 She narrates my thoughts in a baby voice "
    "to Mrs Chen next door, gets every one wrong, then scratches the exact "
    "itchy ear. Hands: 5 stars. Mind-reading: 1. Would stay."
)


def main() -> None:
    assert 1 <= len(LINE) <= 199, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
