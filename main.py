#!/usr/bin/env python3
"""Write one home-recipe line to /output/entry.txt.

Deterministic, standard library only. When /output is not writable
(local smoke test), falls back to ./output/entry.txt beside this file.
"""

import os

ENTRY = (
    "Mom's nasi goreng: yesterday's cold rice, fried in her blackened wok "
    "until the kecap manis sizzles and caramelizes at the edges, under a "
    "lacy-edged egg my little brother always tried to steal whole."
)


# The trick worth stealing: rice cooked the day before, kept cold, then
# fried hard enough that the sweet soy sauce catches at the wok's edges.
# Fresh rice steams and clumps; yesterday's grains stay separate, toast
# in the oil, and carry the caramelised kecap manis in dark speckles.
# The egg goes on last, its white laced and crisp, the yolk still soft
# enough to sauce the rice when somebody breaks it open at the table.


def main() -> None:
    text = ENTRY + "\n"
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(text)
    except OSError:
        here = os.path.dirname(os.path.abspath(__file__))
        out_dir = os.path.join(here, "output")
        os.makedirs(out_dir, exist_ok=True)
        with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
            fh.write(text)


if __name__ == "__main__":
    main()
