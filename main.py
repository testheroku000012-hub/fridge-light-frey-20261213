"""Fridge-light interrogation one-liner for make.fun.

The light speaks at 3 a.m.: a mumbled excuse, a concrete leftover,
a named breakfast blamee, and a final-clause turn on the evidence.
"""

import os

LINE = (
    "Interrogation, 3 a.m.: 'Just water,' you mumbled, mouth full of "
    "Mum's last chocolate pudding; blame your little brother at "
    "breakfast \u2014 the wet spoon confessed."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
