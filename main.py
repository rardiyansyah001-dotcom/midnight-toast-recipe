"""Midnight Salted-Caramel Banana Toast — make.fun bounty entry.

Writes one short toast recipe to <OUTPUT_DIR>/entry.txt: a single slice
of bread plus four ordinary pantry ingredients, ready in five minutes.
"""

import os

TITLE = "Midnight Salted-Caramel Banana Toast"

# The brief allows one slice of bread and at most four ordinary pantry
# ingredients; keep the list here so the guard in check_gate can enforce it.
INGREDIENTS = ("butter", "brown sugar", "banana", "flaky sea salt")

STEPS = [
    "Toast one thick slice of white bread until the edges turn golden and crisp.",
    "Melt 1 tablespoon of butter with 1 tablespoon of brown sugar in a small "
    "pan, swirling until it bubbles into a glossy amber caramel.",
    "Lay in half a banana, sliced into rounds, and fry 1 minute a side until "
    "the edges turn golden and sticky.",
    "Pile the caramel bananas onto the hot toast and spoon the pan caramel "
    "over the top.",
    "Finish with a pinch of flaky sea salt. Sweet, salty, buttery — gone in "
    "four bites.",
]


def build_text() -> str:
    body = " ".join(STEPS)
    return TITLE + "\n\n" + body + "\n"


def check_gate(text: str) -> None:
    if len(INGREDIENTS) > 4:
        raise SystemExit(
            "recipe gate failed: %d pantry ingredients, at most 4 allowed"
            % len(INGREDIENTS)
        )
    if not text.strip():
        raise SystemExit("recipe gate failed: entry is blank")
    if not 1 <= len(text) <= 600:
        raise SystemExit(
            "recipe gate failed: entry is %d chars, must be 1-600" % len(text)
        )


def main() -> None:
    text = build_text()
    check_gate(text)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    entry_path = os.path.join(out_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as handle:
        handle.write(text)
    os.chmod(entry_path, 0o644)


if __name__ == "__main__":
    main()
