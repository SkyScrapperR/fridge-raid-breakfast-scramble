#!/usr/bin/env python3
"""Entry for make.fun: "Fridge Raid Breakfast: The $5 Student Recipe".

Writes one full 10-minute, high-protein breakfast recipe a student can
cook from a basic fridge to $MAKEFUN_OUTPUT_DIR/entry.txt (fallback:
/output/entry.txt). Stdlib only, no network, fully deterministic.

Why this recipe: eggs + Greek yogurt + cheese clear 30g protein from a
basic fridge for about $2.10; one pan, steps in cooking order, amounts
for every ingredient, and the bread toasts in the same pan so there is
almost nothing to wash.
"""

import os
import sys

RECIPE = "\n".join(
    [
        "One-Pan Fridge-Raid Scramble \u2014 10 min, ~32g protein, ~$2.10",
        "Ingredients: 2 eggs, 1/2 cup Greek yogurt, 1 slice bread, "
        "1/2 cup frozen spinach, 1/4 cup shredded cheese, 1 tbsp butter "
        "or oil, salt, pepper, garlic powder, hot sauce.",
        "1. Microwave spinach 1 min; squeeze dry.",
        "2. Melt butter in a pan over medium heat.",
        "3. Whisk eggs with salt, pepper and a pinch of garlic powder; "
        "pour in and stir slowly until just set, about 2 min.",
        "4. Fold in spinach and cheese; cook 30 sec more, until the "
        "cheese melts.",
        "5. Toast the bread in the same pan; spread yogurt on top like "
        "butter, pile the eggs on it.",
        "6. Hot sauce, eat standing up.",
        "Protein ~32g: eggs 12g, yogurt 9g, cheese 7g, bread 4g.",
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
