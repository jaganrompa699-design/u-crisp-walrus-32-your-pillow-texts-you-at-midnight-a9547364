"""Your Pillow Texts You at Midnight — make.fun entry.

Writes one line (at most 140 characters) to /output/entry.txt.
Deterministic, standard library only, no network.
"""

import os

# cool-side flip, settings-menu simile, both-sides snap
LINE = (
    "You flipped me to the cool side at midnight like I'm a settings "
    "menu. I have two sides, darling, and you've disappointed both."
)


def main() -> None:
    assert 1 <= len(LINE) <= 140, len(LINE)
    assert LINE.strip()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
