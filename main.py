"""Defend Your Weirdest Food Combo in One Line — make.fun entry.

Writes one original defense (115 characters, inside the 1-199 gate) to
/output/entry.txt. Pure Python standard library only: no imports beyond
os, no network, no file access outside the output path. Deterministic:
the same bytes are written on every run.
"""

import os

LINE = "I eat pickled ginger on buttered popcorn because the sharp pink bite snaps the buttery fog awake like a fire alarm."


def validate(line):
    """Gate mirror: UTF-8, 1-199 characters, not only whitespace."""
    assert isinstance(line, str) and 1 <= len(line) <= 199
    assert line.strip(), "line must not be only whitespace"
    line.encode("utf-8")
    return line


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(validate(LINE))


if __name__ == "__main__":
    main()
