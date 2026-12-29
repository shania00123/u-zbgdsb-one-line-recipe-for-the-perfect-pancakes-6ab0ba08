#!/usr/bin/env python3
"""Fold the White In Last — make.fun entry for u-zbgdsb-one-line-recipe-for-the-perfect-pancakes-6ab0ba08.

Technique in one line: rested buttermilk batter, whipped egg white folded in
last for lift, small scoops fried medium-low until bubbles pop, brief flip.

Writes the single judged line to /output/entry.txt. The line was chosen by a
local LAWAN-ADU rival duel scored on the published judge brief (see DUEL.md):

    Rest 10 min: 125g flour, 2 tsp baking powder, ½ tsp soda, 180ml buttermilk, 1 yolk, 30g melted butter, pinch salt; fold in whipped white, fry 60ml scoops medium-low till bubbles pop, flip 1 min.
"""

from pathlib import Path

ENTRY = 'Rest 10 min: 125g flour, 2 tsp baking powder, ½ tsp soda, 180ml buttermilk, 1 yolk, 30g melted butter, pinch salt; fold in whipped white, fry 60ml scoops medium-low till bubbles pop, flip 1 min.'
CAP = 200


def _check_gate(entry: str) -> None:
    # Gate guard: the sealed scorer accepts 1-200 characters of UTF-8
    # text on one line. Fail loudly here rather than shipping invalid.
    assert 1 <= len(entry) <= CAP, f"entry is {len(entry)} chars, gate needs 1-{CAP}"
    assert "\n" not in entry, "entry must be a single line"


def main() -> None:
    _check_gate(ENTRY)
    out = Path("/output")
    out.mkdir(parents=True, exist_ok=True)
    # No trailing newline: the gate counts the file's characters.
    target = out / "entry.txt"
    target.write_text(ENTRY, encoding="utf-8")
    assert target.read_text(encoding="utf-8") == ENTRY, "written entry mismatch"


if __name__ == "__main__":
    main()
