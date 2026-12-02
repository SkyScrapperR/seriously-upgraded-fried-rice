#!/usr/bin/env python3
"""The Seriously Upgraded Fried Rice Recipe.

Entry program for make.fun bounty
u-jackxyz72-the-seriously-upgraded-fried-rice-recipe-faa2b02e.

The program writes one complete fried rice recipe to /output/entry.txt:
exact amounts for the sauce, the protein, the vegetables, the egg and the
aromatics; step-by-step cooking with times and heat levels; two variation
ideas; and three tips for grains that stay separate, smoky and never soggy.

The upgrade that lifts this past the usual soy-and-egg formula: nutty brown
butter, chilli crisp and a kecap manis glaze, with the sauce poured around
the wok's edge so it caramelises instead of steaming the rice.
"""

import os

RECIPE = """BROWN BUTTER CHILLI-CRISP FRIED RICE
The upgrade: brown butter, chilli crisp and kecap manis lift plain rice — smoky, savoury, crunchy.
Sauce: 1 tbsp soy, 1 tsp dark soy, 1 tbsp oyster, 1 tbsp kecap manis, 1 tsp sesame oil, 1 tsp vinegar. Rest: 2 cups cold day-old rice, 150g chicken thigh, 2 eggs, 100g peas+carrots, 3 garlic, 1 tsp ginger, 2 spring onion, 1 tbsp chilli crisp, 1 tbsp butter, oil.
1. Mix sauce. 2. Medium-high, scramble eggs 60 sec; set aside. 3. Highest heat, chicken 3 min, browned. 4. Garlic, ginger 30 sec till fragrant. 5. Rice and veg; press, toss 2 min. 6. Sauce round the edge, not on rice; toss 1 min. 7. Butter till nutty, 30 sec; add chilli crisp, eggs, onions; toss 30 sec; serve at once.
Variations: Prawn-lime: 150g prawns for chicken, lime to finish. Mushroom: 200g mushrooms for chicken, extra egg.
Tips: Separate: cold day-old rice, clumps broken by wet hands. Smoky: wok smoking hot, cook in one layer. Never soggy: sauce round the edge, toss fast, serve at once."""

OUTPUT_PATH = "/output/entry.txt"
MIN_CHARS = 1
MAX_CHARS = 1000


def main() -> None:
    text = RECIPE.strip()
    # The gate: /output/entry.txt must be UTF-8 text of 1 to 1000
    # characters, not only white space.
    assert MIN_CHARS <= len(text) <= MAX_CHARS, (
        f"recipe is {len(text)} characters, must be {MIN_CHARS}-{MAX_CHARS}"
    )
    assert text.strip(), "recipe must not be only white space"
    text.encode("utf-8")  # must be valid UTF-8
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(text)  # no trailing newline: the file itself must stay <= 1000 chars
    print(f"wrote {OUTPUT_PATH} ({len(text)} characters)")


if __name__ == "__main__":
    main()
