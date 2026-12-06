"""One Perfect Dish: Soto Ayam Lamongan.

Writes a single concrete Indonesian recipe to /output/entry.txt.
Python standard library only; fully deterministic.
"""

import os

RECIPE = """SOTO AYAM LAMONGAN — East Java's golden chicken soup

Turmeric and lemongrass rise off golden broth; fried shallots crackle on top.

Serves 4 · 45 min

YOU NEED
1 kg chicken, 2 L water, 3 lemongrass, 4 kaffir lime leaves, galangal, ginger, 5 garlic, 8 shallots, 3 candlenuts, 1 tsp turmeric, 1 tsp coriander, salt, sugar. To serve: 200 g vermicelli, 4 boiled eggs, bean sprouts, lime, sambal, kecap manis.

MAKE IT
1. Boil chicken with lemongrass, lime leaves, galangal and ginger. Skim; simmer 25 min until tender. Lift out, shred; keep simmering.
2. Blend garlic, shallots, candlenuts, turmeric, coriander to a paste. Fry in 3 tbsp oil, medium heat, 4 min, until fragrant and golden.
3. Stir paste into broth with 1 tbsp salt and 1 tsp sugar. Taste: savory, warm, bright.
4. Soften vermicelli in hot water 2 min; drain. Ladle broth over vermicelli, chicken and sprouts. Top with egg, fried shallots. Serve with lime, sambal, kecap manis.

Spoon in, squeeze the lime — the bowl you will crave."""


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(RECIPE)
    print("wrote /output/entry.txt (%d characters)" % len(RECIPE))


if __name__ == "__main__":
    main()
