#!/usr/bin/env python3
"""One-pound banana cake recipe writer.

Deterministic, stdlib-only. Writes a single classic banana cake recipe
(one pound each of flour, butter, sugar, eggs and very ripe bananas,
amounts in pounds and grams) to /output/entry.txt, max 1000 characters.
"""

import os

RECIPE = """ONE-POUND BANANA CAKE

1 lb (454 g) each: plain flour, softened butter, caster sugar, eggs (about 9 large), very ripe bananas.

Heat oven to 180C (350F). Grease and line a 23 cm round tin.
Mash bananas until almost smooth; flecks are fine.
Cream butter and sugar 4-5 min until pale and fluffy. Beat in eggs one at a time, then stir in banana and 1 tsp vanilla.
Fold in flour and 2 tsp baking powder in two batches; stop when no dry flour shows.
Scrape into tin, level top. Bake 55-65 min until a skewer comes out clean and top springs back. Cool in tin 10 min, then turn out onto a rack.

VARIATIONS
1. Chocolate chip: fold in 100 g dark chocolate chips.
2. Spiced walnut: add 1 tsp cinnamon and 80 g chopped walnuts.

TIPS
1. Moist crumb: use soft, black-spotted bananas; pull it out when the skewer shows a few moist crumbs.
2. Even rise: butter and eggs at room temperature; don't open the oven before 45 min.
3. Banana flavour: mash, never blend, bananas; a pinch of salt lifts the fruit.
"""


def main():
    text = RECIPE.strip() + "\n"
    assert 1 <= len(text) <= 1000, f"recipe is {len(text)} chars, must be 1-1000"
    assert text.strip(), "recipe must not be only whitespace"
    text.encode("utf-8")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote /output/entry.txt ({len(text)} characters)")


if __name__ == "__main__":
    main()
