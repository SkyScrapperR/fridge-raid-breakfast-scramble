#!/usr/bin/env python3
"""Entry for make.fun: "Fridge Raid Breakfast: The $5 Student Recipe".

Writes one full 10-minute, high-protein breakfast recipe a student can
cook from a basic fridge to $MAKEFUN_OUTPUT_DIR/entry.txt (fallback:
`/output/entry.txt`). Stdlib only, no network, fully deterministic.

Why this recipe beats the live burrito (35g protein, ~$1.90): it keeps
the same one-pan, portable, eat-walking-to-class shape, but adds a cool
Greek-yogurt + hot-sauce drizzle and toasts the wrap crisp on both
sides instead of rolling a soft burrito. That lifts protein to ~45g
(yogurt adds an honest 10g per 100g) and makes it taste better -- hot,
crispy, melty, with a cool tangy drizzle -- for only ~$0.50 more,
still ~$2.40, well inside a student budget. Protein and cost are
counted, not guessed: 3 eggs 18g, yogurt 10g, cheddar 7g, beans 4g,
tortilla 4g, spinach 2g = ~45g; eggs ~$0.75 + tortilla ~$0.30 +
beans ~$0.25 + cheese ~$0.35 + spinach ~$0.20 + yogurt ~$0.50 +
oil/spices ~$0.05 = ~$2.40. Steps take about 9 min in total, inside
the 10-minute brief. The yogurt is drizzled on after toasting, never
cooked: it stays cool and tangy against the hot crisp wrap, and its
protein survives the pan untouched.
"""

import os
import sys

RECIPE = "\n".join(
    [
        "Crispy Breakfast Wrap \u2014 10 min, ~45g protein, ~$2.40",
        "Ingredients: 1 large flour tortilla, 3 eggs, 1/4 cup canned black beans, "
        "1/4 cup shredded cheddar, 1/2 cup frozen spinach, 100g Greek yogurt, 1 tbsp oil, salt, "
        "pepper, hot sauce.",
        "1. Heat oil in a pan over medium heat; cook the spinach 2 min until dry.",
        "2. Add the beans and mash lightly with a fork, 1 min.",
        "3. Beat the eggs with salt and pepper; pour in and stir until just set, 2 min.",
        "4. Sprinkle the cheese over; cover 30 sec until melted.",
        "5. Spoon it all onto the tortilla, fold in half, and toast in the same pan 1 min each side until crisp.",
        "6. Stir hot sauce into the yogurt; drizzle over the wrap. Eat it walking to class.",
        "Protein ~45g: eggs 18g, yogurt 10g, cheese 7g, beans 4g, tortilla 4g, spinach 2g.",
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
