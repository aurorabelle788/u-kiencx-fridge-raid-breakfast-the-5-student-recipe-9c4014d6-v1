#!/usr/bin/env python3
"""Fridge Raid Breakfast: The $5 Student Recipe Contest.

Writes one full recipe to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR
outside the grader's container). Standard library only.
"""

import os

RECIPE = """The Golden Fridge-Raid Fold

One pan, 8 minutes, ~30g protein. A spinach-and-cheddar omelette folded over buttered toast, finished with cool yogurt.

Ingredients (1 serving)
- 2 eggs
- A handful of frozen spinach (about 50g)
- 30g cheddar, grated
- 2 slices of bread
- 2 tbsp Greek yogurt
- 1 tsp butter, salt and pepper
- Chilli flakes, if you have them

Steps
1. Toast the bread. Melt the butter in a pan over medium heat.
2. Tip in the frozen spinach and cook 2 minutes until wilted and dry.
3. Beat the eggs with salt and pepper, then pour over the spinach.
4. When the edges set, after about 1 minute, scatter the cheddar over one half.
5. Fold the omelette in half and slide it onto the toast.
6. Top with the yogurt and a pinch of chilli flakes. Eat at once.

Protein: ~30g per serving (eggs 12g, cheddar 7g, bread 8g, yogurt 3g)."""


def main() -> None:
    # Gate self-check: the scorer needs 1-1000 UTF-8 characters, not only
    # whitespace. Fail loudly here instead of shipping an invalid entry.
    if not 1 <= len(RECIPE) <= 1000:
        raise SystemExit(f"recipe is {len(RECIPE)} characters, gate needs 1-1000")
    if not RECIPE.strip():
        raise SystemExit("recipe is only whitespace")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(RECIPE)
    print(f"entry.txt written to {path} ({len(RECIPE)} characters)")


if __name__ == "__main__":
    main()
