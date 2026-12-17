"""The Perfect Iced Matcha Latte in Grams.

Writes the recipe text to /output/entry.txt (the make.fun gate requires
UTF-8 text of 1 to 500 characters). Deterministic, stdlib only, no network.
"""

import os

RECIPE = (
    "The Perfect Iced Matcha Latte \u2014 in Grams\n"
    "\n"
    "Sift 4 g ceremonial matcha into a bowl. Add 60 g water at 80\u00b0C and "
    "whisk in a fast M shape for 15 seconds until smooth and frothy. Fill a "
    "tall glass with 150 g ice, pour in 180 g cold milk, then 10 g honey or "
    "syrup. Slowly pour the matcha over the back of a spoon so it floats in "
    "a green layer above the milk. Stir before drinking.\n"
    "\n"
    "Tip: keep the water at 80\u00b0C, never boiling \u2014 hotter water makes "
    "matcha bitter."
)


def main() -> None:
    # Self-check against the competition gate before writing: the sealed
    # scorer requires UTF-8 text of 1 to 500 characters, not only whitespace.
    if not 1 <= len(RECIPE) <= 500:
        raise ValueError(f"recipe is {len(RECIPE)} chars, gate allows 1-500")
    if not RECIPE.strip():
        raise ValueError("recipe is only whitespace")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(RECIPE)
    print(f"wrote /output/entry.txt ({len(RECIPE)} chars)")


if __name__ == "__main__":
    main()
