"""Kitchen Perfumery: An Inspired-by J'adore Recipe entry.

Writes one original inspired-by perfume recipe (not the proprietary
formula) to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).
Gate: 1-900 UTF-8 characters.
"""

import os

ENTRY = """Golden Hour — inspired by J'adore (original blend, not the proprietary formula)
For one 30 ml bottle: 24 g perfumer's alcohol plus fragrance oils/accords.
Base: musk 3 drops, vanilla 2, cedar 2, blackberry 1.
Heart: jasmine 4 drops, lily-of-the-valley 2, tuberose 2, freesia 2, rose 3, orchid 1, plum 1, violet 1.
Top: pear 2 drops, melon 1, magnolia 2, peach 2, mandarin 3, bergamot 3.
Mix: Stir the base oils into the alcohol in a glass bottle until clear. Add the heart oils one by one, swirling after each, so white florals bloom over the warm base. Finish with the top oils, cap, and shake for 30 seconds.
Macerate 14 days in a dark cupboard, shaking daily the first week; citrus-fruit brightness will soften into the jasmine-rose heart over musky vanilla.
Patch test inside your elbow for 24 hours, follow each supplier's skin-use limit, and skip it if redness or itching appears."""


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
