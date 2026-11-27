#!/usr/bin/env python3
"""make.fun entry: "The Best Meal You Ever Had" (u-pangg7-the-best-meal-you-ever-had-a3ac0f85).

Writes the entry sentence to entry.txt under MAKEFUN_OUTPUT_DIR (default /output).

Gate (from the contest RULES.txt): /output/entry.txt must be one sentence of
at most 200 characters, UTF-8, not only whitespace. This program writes the
sentence with no trailing newline so the output is exactly the entry.

Why this sentence fits the brief: the contest asks for the best meal you ever
had, and the winning entries read as memories rather than menus. The sentence
stays concrete and sensory — dumplings eaten standing up, a table covered in
flour — and lands on a small personal moment (a grandmother pretending not to
notice a fourth helping) that makes the meal feel real instead of generic.
"""
import os

ENTRY = (
    "My grandmother's dumplings, eaten standing in her kitchen because the "
    "table was covered in flour, while she pretended not to see me take a fourth."
)


def main() -> None:
    assert 0 < len(ENTRY) <= 200, "entry must be 1..200 characters"
    assert ENTRY.strip() == ENTRY and ENTRY.strip(), "entry must not be blank"
    assert "\n" not in ENTRY, "entry must be a single line/sentence"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
