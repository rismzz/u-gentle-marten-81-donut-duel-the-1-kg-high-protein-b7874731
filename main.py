#!/usr/bin/env python3
"""Donut Duel: The 1 kg High-Protein Recipe.

Writes one complete donut recipe for 1 kg of high-protein flour to
/output/entry.txt (gate: UTF-8 text, 1-1000 characters).

Baker's percentages (flour = 100%): yeast 1.1%, sugar 12%, salt 1.8%,
eggs 20%, milk 42%, butter 10% -> hydration (milk + eggs) 62%, a workable
enriched-dough range for strong flour. Total dough ~1879 g, makes 24 donuts.
Protein: flour 1000g x 12.5% = 125g, eggs 200g x 12.6% = 25g,
milk 420g x 3.4% = 14g, butter 100g x 0.9% = 1g -> ~165g per batch,
~6.9g per donut.
"""

import os

RECIPE = (
    "GOLDEN HIGH-PROTEIN DONUTS - 1 kg flour, makes 24\n"
    "DOUGH: 1000g high-protein flour, 11g instant yeast, 120g sugar, 18g salt, "
    "4 eggs (200g), 420ml warm milk, 100g soft butter, 10g vanilla.\n"
    "1. Mix flour and milk; rest 20 min. Add yeast, sugar, salt, eggs, vanilla; "
    "knead 10 min. Add butter; knead 8 min until smooth and stretchy (windowpane test).\n"
    "2. Proof 60-90 min at 25\u00b0C until doubled. Roll 1.5cm thick, cut 8cm rings, "
    "rest 30-45 min until puffy.\n"
    "3. Fry at 175\u00b0C, 60-75 sec a side until deep golden. Drain 2 min on a rack.\n"
    "TOPPINGS: (1) Vanilla glaze: 150g icing sugar + 3 tbsp milk + 1 tsp vanilla. "
    "(2) Cinnamon sugar: 100g sugar + 2 tsp cinnamon; toss warm donuts.\n"
    "TIPS: (1) Keep oil at 175°C - cooler oil soaks in and turns donuts greasy; "
    "test with a scrap first. (2) Do not over-proof; puffy, not collapsed, or rings "
    "deflate in the oil. (3) Cool 5 min before glazing so it sets instead of melting; "
    "store airtight to stay soft.\n"
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = RECIPE
    assert 1 <= len(text) <= 1000, f"entry length {len(text)} outside 1-1000"
    assert text.strip(), "entry is whitespace only"
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote {path}: {len(text)} chars, {len(text.encode('utf-8'))} bytes")
    # Explicit verification of the recipe's arithmetic (also in the docstring).
    dough = 1000 + 11 + 120 + 18 + 200 + 420 + 100 + 10
    protein = 1000 * 0.125 + 200 * 0.126 + 420 * 0.034 + 100 * 0.009
    print(f"dough total: {dough} g (flour 1000 g); protein ~{protein:.0f} g/batch, "
          f"~{protein / 24:.1f} g/donut; hydration {(420 + 200) / 1000 * 100:.0f}%")


if __name__ == "__main__":
    main()
