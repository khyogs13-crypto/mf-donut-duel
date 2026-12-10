"""Donut Duel entry: writes one complete donut recipe to /output/entry.txt.

Deterministic, stdlib only. The output directory is taken from the
MAKEFUN_OUTPUT_DIR environment variable when set, else /output.
"""

import os

RECIPE = """Brown-Butter Cinnamon Sugar Donuts (baked, makes 8)

Dough: 190 g plain flour, 100 g caster sugar, 1 tsp baking powder, 1/2 tsp baking soda, 1/2 tsp fine salt, 1 tsp ground cinnamon, 120 ml whole milk, 1 egg, 40 g brown butter, melted and cooled, 1 tsp vanilla extract.

Method: Heat the oven to 180°C (350°F) and grease a donut pan. Whisk the flour, sugar, baking powder, baking soda, salt and cinnamon in a large bowl. In a jug whisk the milk, egg, brown butter and vanilla. Pour the wet mix into the dry and stir just until smooth, about 30 seconds; do not overmix or the donuts turn tough. Spoon the batter into the pan, filling each ring two-thirds full. Bake 10-12 minutes until springy and a skewer comes out clean. Cool in the pan for 5 minutes, then turn out onto a wire rack.

Cinnamon sugar: Mix 60 g caster sugar with 1 tsp ground cinnamon. Brush each warm donut with 20 g melted butter, then roll in the sugar until evenly coated.

Serve warm, the same day they are baked.
"""


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = RECIPE.strip() + "\n"
    assert 1 <= len(text) <= 1000, f"entry length {len(text)} out of range"
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
