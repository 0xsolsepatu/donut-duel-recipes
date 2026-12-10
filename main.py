"""Donut Duel entry: writes one donut recipe to /output/entry.txt.

Deterministic: no input, no randomness, no network. The recipe is a
fixed string, written verbatim as UTF-8.
"""

import os

ENTRY = """Brown-Butter Maple Donuts (makes 12)

Dough: 500g bread flour, 60g sugar, 7g instant yeast, 10g fine salt, 2 large eggs, 240ml whole milk at 40C, 60g soft unsalted butter, 1 tsp vanilla.
Glaze: 40g butter, 120g icing sugar, 2 tbsp pure maple syrup, 2 tbsp milk, pinch of salt.

1. Whisk the dry ingredients in a bowl. Add eggs, warm milk and vanilla; mix to a shaggy dough.
2. Knead 8-10 min until smooth, working in butter a knob at a time until glossy.
3. Cover; rise 60-90 min in a warm place until doubled.
4. Roll 1.5cm thick on a floured surface. Cut 12 rings (8cm cutter, 2.5cm hole); re-roll scraps once.
5. Proof on floured trays 30-45 min until puffy; a poke should spring back slowly.
6. Heat oil to 175C. Fry 3 at a time, 60-75 sec a side, until deep golden. Drain on a rack; cool 10 min.
7. Brown butter until nutty and amber, 2-3 min. Whisk in icing sugar, maple syrup, milk and salt.
8. Dip tops of warm donuts; set 5 min. Serve."""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
