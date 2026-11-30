#!/usr/bin/env python3
"""Writes one complete high-protein donut recipe for 1 kg flour to /output/entry.txt."""
import os

RECIPE = """Fluffy Donuts from 1 kg High-Protein Flour (about 24)

Ingredients: 1000 g high-protein flour, 12 g instant yeast, 100 g sugar, 18 g salt, 3 eggs, 420 ml warm milk (35C), 90 g butter, oil for frying.

1. Stir yeast and 1 tbsp sugar into milk; rest 10 minutes until foamy.
2. Mix flour, remaining sugar and salt. Add eggs and milk; knead 8 minutes.
3. Add butter; knead 8 more minutes until it passes the windowpane test. Rest 15 minutes.
4. Cover and rise 60-75 minutes at 28C until doubled.
5. Roll 1.5 cm thick, cut rings, rest 30 minutes.
6. Fry 4-5 at a time at 175C, 60-90 seconds per side, until golden. Drain on a rack.

Toppings: (1) Vanilla glaze: 150 g icing sugar, 3 tbsp milk, 1 tsp vanilla; dip warm donuts. (2) Cinnamon sugar: toss warm donuts in 100 g sugar and 2 tsp cinnamon.

Tips: 1. Keep oil at 170-180C; cooler oil soaks in and makes greasy donuts. 2. Poke test: if the dent springs back slowly, fry now; over-proofed donuts collapse. 3. Glaze warm, store airtight to stay soft."""

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(RECIPE)

if __name__ == "__main__":
    main()
