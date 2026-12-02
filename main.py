#!/usr/bin/env python3
"""The Seriously Upgraded Fried Rice Recipe.

Entry program for make.fun bounty
u-jackxyz72-the-seriously-upgraded-fried-rice-recipe-faa2b02e.

The program writes one complete fried rice recipe to /output/entry.txt:
exact amounts for the sauce, the protein, the vegetables, the egg and the
aromatics; step-by-step cooking with times and heat levels; two variation
ideas; and three tips for grains that stay separate, smoky and never soggy.

The upgrade that lifts this past the usual soy-and-egg formula: nutty brown
butter made first as the cooking fat, sweet lap cheong rendered till its
edges curl, and the rice pressed flat and left still so its base turns
golden and crisp, with chilli crisp and a kecap manis glaze folded in at
the end and the sauce poured around the wok's edge so it caramelises
instead of steaming the rice.
"""

import os

RECIPE = """CRISPY BROWN BUTTER CHILLI-CRISP FRIED RICE
Upgrade: nutty brown butter, chilli crisp, kecap glaze, rice pressed crisp underneath. Glossy, savoury.
Sauce: 1 tbsp soy, 1 tsp dark soy, 1 tbsp oyster, 1 tbsp kecap manis, 1 tsp sesame, 1 tsp vinegar. Rest: 2 cups cold day-old rice, 100g lap cheong, 2 eggs, 100g peas+corn, 3 garlic cloves, 1 tsp ginger, 2 spring onion, 1 tbsp chilli crisp, 1 tbsp butter.
1. Mix sauce. 2. Butter, medium, till foaming, nutty, 60 sec; eggs into golden ribbons, 60 sec; set aside. 3. Highest heat, lap cheong 2 min till curled. 4. Garlic, ginger 30 sec till fragrant. 5. Rice, veg; press flat, still 90 sec till base crisps, toss 1 min. 6. Sauce round edge, not on rice; toss 1 min till glossy; fold in crisp, eggs, onions. Serve.
Variations: Prawn-lime: 150g prawns, lime, coriander. Mushroom-miso: 200g mushrooms, 1 tsp miso in sauce.
Tips: Separate: cold day-old rice, wet hands, no clumps. Smoky: wok smoking hot, one layer. Never soggy: sauce round edge, toss fast."""

OUTPUT_PATH = "/output/entry.txt"
MIN_CHARS = 1
MAX_CHARS = 1000


def main() -> None:
    text = RECIPE.strip()
    # The gate: /output/entry.txt must be UTF-8 text of 1 to 1000
    # characters, not only white space. The recipe is exactly 999
    # characters (all ASCII, so 999 bytes too): the crispy-base press in
    # step 5 is the upgrade's centrepiece, so it stays even at this budget.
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
