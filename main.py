#!/usr/bin/env python3
"""Entry for make.fun: "Fridge Raid Breakfast: The $5 Student Recipe".

Writes one full 10-minute, high-protein breakfast recipe a student can
cook from a basic fridge to $MAKEFUN_OUTPUT_DIR/entry.txt (fallback:
`/output/entry.txt`). Stdlib only, no network, fully deterministic.

Why this recipe beats a plain scramble: it needs ONE pan and a hob and
nothing else -- the old version needed a microwave too, which many dorm
rooms do not have. The spinach cooks in the pan, the beans add cheap
protein and fibre, and the whole thing rolls into a burrito a student
can eat walking to class -- portable beats a plate when the first
lecture starts in ten minutes. Protein and cost are counted, not guessed:
3 eggs 18g, cheddar 7g, beans 4g, tortilla 4g, spinach 2g = ~35g;
eggs ~$0.75 + tortilla ~$0.30 + beans ~$0.25 + cheese ~$0.35 +
spinach ~$0.20 + oil/spices ~$0.05 = ~$1.90. Steps take about 8 min
in total, inside the 10-minute brief.
"""

import os
import sys

RECIPE = "\n".join(
    [
        "One-Pan Breakfast Burrito \u2014 10 min, ~35g protein, ~$1.90",
        "Ingredients: 1 large flour tortilla, 3 eggs, 1/4 cup canned black beans, "
        "1/4 cup shredded cheddar, 1/2 cup frozen spinach, 1 tbsp oil, salt, "
        "pepper, hot sauce.",
        "1. Heat oil in a pan over medium heat; cook the spinach 2 min until dry.",
        "2. Add the beans and mash lightly with a fork, 1 min.",
        "3. Beat the eggs with salt and pepper; pour in and stir until just set, 2 min.",
        "4. Sprinkle the cheese over the top; cover 30 sec until melted.",
        "5. Spoon it all onto the tortilla, roll tight, and toast seam-side down "
        "in the same pan 1 min.",
        "6. Hot sauce. Eat it walking to class.",
        "Protein ~35g: eggs 18g, cheese 7g, beans 4g, tortilla 4g, spinach 2g.",
    ]
)


def main() -> int:
    if not (1 <= len(RECIPE) <= 1000):
        print(f"recipe length {len(RECIPE)} out of range 1-1000", file=sys.stderr)
        return 1
    if RECIPE != RECIPE.strip():
        print("recipe has leading/trailing whitespace", file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # Write exactly the recipe, no trailing newline.
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(RECIPE)
    # Read back and verify: the file must hold exactly the recipe, nothing more.
    with open(path, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    if written != RECIPE:
        print("entry.txt does not match the recipe after writing", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
