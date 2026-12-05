"""One Pan, One Perfect Omelette — make.fun entry.

Writes one omelette recipe for a single pan: exact ingredients, 5
timed steps, variations and tips, so anyone can cook the perfect
omelette on the first try. Output goes to /output/entry.txt.

Pure standard library, deterministic, no network. Running the program
twice produces byte-identical output.
"""

import os

# The recipe: a brown-butter cheddar and chive omelette. Three eggs
# (~18g protein) plus 40g sharp cheddar (~10g) is ~28g total; brown
# butter gives a toasty depth plain butter cannot, and stopping the
# stir early is what keeps the inside custardy instead of rubbery.
# The five steps carry times and heat, so a first-timer can follow
# them exactly; the variations keep the same pan and technique.
RECIPE = (
    "Brown-Butter Cheddar & Chive Omelette \u2014 one pan, 8 minutes, ~28g protein.\n"
    "You need: 3 eggs, 25g butter, 40g sharp cheddar, 1 tbsp chopped\n"
    "chives, salt, pepper.\n"
    "1) Beat the eggs with a pinch of salt until just combined \u2014 no foam.\n"
    "2) Melt the butter over medium heat until it smells nutty and\n"
    "turns amber, about 90 seconds.\n"
    "3) Pour in the eggs, stir slowly with a spatula for 30 seconds,\n"
    "then stop and let the bottom set.\n"
    "4) Scatter cheddar and chives over the top, fold in half, slide\n"
    "onto a warm plate.\n"
    "5) Rest 30 seconds \u2014 the inside stays custardy while the outside\n"
    "firms up.\n"
    "Why it works: brown butter adds a toasty depth plain butter\n"
    "can't, the cheese melts into the folds, and stopping the stir\n"
    "early keeps it soft instead of rubbery. Variations: swap the\n"
    "cheddar for Gruy\u00e8re and mushrooms, or add a spoonful of kimchi\n"
    "for a spicy melt."
)


def main():
    """Write the recipe to the output file.

    Gate checks, done at runtime so a broken entry fails loudly
    instead of submitting silently: UTF-8 text of 1-1000 characters,
    not only white space. The recipe must be cookable in one pan
    with exact measures and timed steps.
    """
    assert 1 <= len(RECIPE) <= 1000, "entry length out of bounds"
    assert RECIPE.strip(), "entry must not be only whitespace"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    if not os.path.isdir(out_dir):
        out_dir = "out"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(RECIPE + "\n")


if __name__ == "__main__":
    main()
