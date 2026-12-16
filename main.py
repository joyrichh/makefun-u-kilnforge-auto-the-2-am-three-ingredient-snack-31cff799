#!/usr/bin/env python3
"""Cheese-Lace Tortilla — a three-ingredient snack for 2 a.m.

The whole recipe turns on reversing the usual order. Most people put
cheese on a tortilla and hope for crunch; here the mozzarella is fried
first, alone in a dry pan, until it becomes a lacy, crisping sheet, and
the tortilla is pressed onto that sheet so the cheese becomes the crust.
Chilli crisp earns its place as the third ingredient because one spoonful
from one jar delivers heat, oil, and umami at once — nothing else needs
to come out of the cupboard. No fourth ingredient is sneaked in: no oil
(the cheese brings its own fat), no salt (the cheese and chilli crisp
cover it), no oven, no plate.
"""

import os

# Bounty gate: entry.txt must be 1-600 characters including the final newline.
LIMIT = 600

RECIPE = """\
CHEESE-LACE TORTILLA
You need: 1 flour tortilla, 60g grated mozzarella, 1 tsp chilli crisp.
1. Dry-fry the mozzarella in a nonstick pan over medium heat until it melts into one lacy sheet, about 2 minutes.
2. Lay the tortilla on top, press 20 seconds, then flip and toast 30 seconds.
3. Fold in half, spoon the chilli crisp inside, wait 1 minute so it crisps, and eat over the sink.
Salty, crunchy, cheesy, hot — no plate, no washing-up, back to bed in five minutes."""


def serve() -> str:
    """Return the recipe with its trailing newline, gate-checked."""
    plated = RECIPE + "\n"
    assert 1 <= len(plated) <= LIMIT, f"recipe is {len(plated)} chars, gate is {LIMIT}"
    # Exactly three ingredients are named on the "You need:" line, and each
    # one must actually be used in the method below it.
    need_line = RECIPE.splitlines()[1]
    assert need_line.count(",") == 2, "ingredient list must hold exactly three items"
    for ingredient in ("tortilla", "mozzarella", "chilli crisp"):
        assert ingredient in need_line, f"{ingredient} missing from ingredient list"
        assert RECIPE.lower().count(ingredient) >= 2, f"{ingredient} never used"
    return plated


if __name__ == "__main__":
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(serve())
    print(f"Snack served to {path} ({len(RECIPE) + 1} chars incl. newline, gate {LIMIT}).")
