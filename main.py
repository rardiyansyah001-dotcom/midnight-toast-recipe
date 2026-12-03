"""Midnight Chilli-Crisp Peanut Toast - make.fun entry (v3).

Writes the recipe text to $OUTPUT_DIR/entry.txt (default /output).
Deterministic: the text is a fixed constant, so every run writes
identical bytes. Only the file this program creates is chmodded.
"""

import os

RECIPE = (
    "Midnight Chilli-Crisp Peanut Toast\n"
    "\n"
    "Toast one thick slice of white bread until golden and crisp at the edges. "
    "Spread 2 tablespoons of smooth peanut butter over the hot slice so it melts "
    "into every crumb. Spoon 1 tablespoon of chilli crisp on top and let its "
    "crunchy, garlicky oil pool and glisten. Drizzle 1 teaspoon of honey in a "
    "slow zigzag, then scatter 1 teaspoon of toasted sesame seeds. Sweet, "
    "salty, spicy and crunchy-creamy in five minutes \u2014 no pan, no fuss, "
    "just a midnight bite that hits every craving at once."
)

# The brief allows one slice of bread plus at most four pantry ingredients.
INGREDIENTS = [
    "smooth peanut butter",
    "chilli crisp",
    "honey",
    "toasted sesame seeds",
]
MAX_PANTRY_INGREDIENTS = 4


def main() -> None:
    if len(INGREDIENTS) > MAX_PANTRY_INGREDIENTS:
        raise ValueError("too many pantry ingredients for the brief")
    text = RECIPE
    if not (1 <= len(text) <= 600) or not text.strip():
        raise ValueError("recipe text outside the 1-600 character gate")
    missing = [name for name in INGREDIENTS if name.lower() not in text.lower()]
    if missing:
        raise ValueError(f"recipe text omits pantry ingredients: {missing}")
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
