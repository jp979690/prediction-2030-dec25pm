#!/usr/bin/env python3
"""Funniest One-Line World Prediction for 2030

2030: the fridge orders groceries and judges you for them.
"""
import os

TEXT = "By 2030 your fridge will order the groceries, cook nothing, and still send a weekly report titled 'We Need To Talk About The Cheese.'"
assert len(TEXT) + 1 <= 180


def main() -> None:
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as h:
        h.write(TEXT + "\n")


if __name__ == "__main__":
    main()
