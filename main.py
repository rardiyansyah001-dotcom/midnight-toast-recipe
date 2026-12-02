"""Midnight Soy-Honey Butter Toast — make.fun bounty entry.

Writes a single toast recipe (one slice, four pantry ingredients,
fast steps) to <OUTPUT_DIR>/entry.txt.
"""

import os

RECIPE = (
    "Midnight Soy-Honey Butter Toast\n"
    "\n"
    "Toast one thick slice of white bread until the edges turn golden "
    "and the crust crackles. Meanwhile, in a small pan, melt 1 tablespoon "
    "of butter with 1 teaspoon of honey and 1 teaspoon of soy sauce, "
    "swirling until it bubbles into a glossy, salty-sweet caramel. "
    "Brush it thickly over the hot toast so it sinks into the crumb. "
    "Scatter 1 teaspoon of toasted sesame seeds on top. Eat it at once, "
    "while the butter is still molten \u2014 sweet, salty, nutty, gone in "
    "four bites."
)


def main() -> None:
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    text = RECIPE.rstrip("\n") + "\n"
    if not text.strip() or not 1 <= len(text) <= 600:
        raise SystemExit(
            f"recipe fails contest gate: {len(text)} chars, must be 1-600 and non-blank"
        )
    with open(entry_path, "w", encoding="utf-8") as f:
        f.write(text)
    os.chmod(entry_path, 0o644)


if __name__ == "__main__":
    main()
