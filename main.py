# SPDX-License-Identifier: MIT
"""Write a short vanilla-coffee room-scent recipe to /output/entry.txt."""

import os

TEXT = """Velvet Cafe Simmer Pot

Ingredients: 750 ml water; 2 tbsp coffee beans, lightly cracked (not ground, so coffee stays round); 1 tsp vanilla extract; 1 tsp cocoa; 1 tbsp brown sugar; 2 x 5-cm strips orange peel, no pith; 3 crushed cardamom pods; 1 tbsp toasted rice; pinch of salt.

Steps: 1) Add all but vanilla to a small pan. 2) Barely simmer, never boil, on lowest heat 35-45 minutes, lid ajar. 3) Stir in vanilla for final 10 minutes. Top up with 250 ml hot water below half-full; refresh peel/cardamom after 2 hours, then discard.

Scent: top notes of orange/cardamom sparkle, a heart of coffee and cocoa melts into equal creamy vanilla, and brown sugar/toasted rice leave a warm cashmere base. Room scent only: not for skin; keep from children/pets, never leave unattended.
"""


def main() -> None:
    assert 1 <= len(TEXT) <= 800, len(TEXT)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(TEXT)


if __name__ == "__main__":
    main()
