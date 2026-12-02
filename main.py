"""Miso Brown-Butter Fried Rice — a make.fun entry.

The program writes one complete fried rice recipe to /output/entry.txt.
Fully deterministic: fixed text, no network, no clock, no randomness,
standard library only.
"""

import os

RECIPE = (
    "MISO BROWN-BUTTER FRIED RICE\n"
    "Brown butter, white miso, chilli crisp and salted egg yolk lift plain rice beyond soy-and-egg.\n"
    "\n"
    "SAUCE: 1 tbsp white miso, 1 tbsp soy, 1 tsp sesame oil, 1 tsp chilli crisp, 1 tsp sugar.\n"
    "RICE: 3 cups day-old jasmine rice, 150 g diced chicken thigh, 2 eggs, 1 cup peas and carrots, 3 spring onions, 3 garlic cloves, 1 tsp ginger, 1 salted egg yolk.\n"
    "\n"
    "1. Heat 1 tbsp oil, wok on HIGH, 1 min. Fry chicken 3 min till golden; set aside.\n"
    "2. Melt 2 tbsp butter, MEDIUM-HIGH, 1 min, till nutty; add garlic, ginger, 30 sec.\n"
    "3. Push aside; scramble eggs, MEDIUM, 1 min, into ribbons.\n"
    "4. Add rice on HIGH, 2 min, tossing so grains toast.\n"
    "5. Stir in sauce, veg, chicken, HIGH, 2 min. Fold in yolk and onions off heat.\n"
    "\n"
    "VARIATIONS: 150 g prawns for chicken; or 1 tsp gochujang for a Korean kick.\n"
    "\n"
    "TIPS: (1) Cold day-old rice only — warm rice steams and clumps. (2) Wok ripping hot, never crowded — grains fry, not steam. (3) Sauce last; soaking rice early makes it soggy."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()
