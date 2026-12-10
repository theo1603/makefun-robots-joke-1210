#!/usr/bin/env python3
"""Write one single-line joke about robots quietly taking over everyday life."""

import os

JOKE = (
    "Since the laundry robot moved in, every sock comes back in a perfect "
    "pair, except one lone sock it keeps each Friday — a hostage, I think, "
    "so I remember who's in charge."
)


def main() -> None:
    line = JOKE.strip()
    assert 1 <= len(line) <= 240, f"joke must be 1-240 chars, got {len(line)}"
    assert "\n" not in line and "\r" not in line, "joke must be a single line"
    assert line.strip(), "joke must not be only whitespace"

    out_path = "/output/entry.txt"
    try:
        os.makedirs(os.path.dirname(out_path), exist_ok=True)
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(line + "\n")
    except OSError:
        out_path = os.path.join(".", "output", "entry.txt")
        os.makedirs(os.path.dirname(out_path), exist_ok=True)
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(line + "\n")

    print(line)
    print(f"({len(line)} chars) -> {out_path}")


if __name__ == "__main__":
    main()
