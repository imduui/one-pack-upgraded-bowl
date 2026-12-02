#!/usr/bin/env python3
"""One Pack, One Seriously Upgraded Bowl.

Writes a complete upgraded instant-noodle recipe (one single pack) to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt). Stdlib only.
"""
import os
import sys

RECIPE = """BLACK-GARLIC MISO RAMEN - 1 PACK

BROTH: 400 ml water, the sachet, 1 tbsp white miso, 1 tsp soy, 1 tsp mirin, 1/2 tsp sesame oil.
PROTEIN: 80 g chicken thigh, sliced (or 100 g firm tofu).
VEG: 60 g mushrooms, 30 g spinach, 40 g sweetcorn, 2 spring onions.
EGG: 1 egg, 6.5-min, halved.
TOPPINGS: 1 tbsp black-garlic oil, 1 tsp sesame, pinch chilli.

1. Boil egg 6.5 min, ice-bath 2 min, peel, halve.
2. Brown 15 g butter 2 min, medium; fry mushrooms 3 min.
3. Boil water, whisk in sachet, miso, soy, mirin; simmer chicken 3 min, medium.
4. Add noodles, 2 min 30 s, high, stir once; spinach, sweetcorn in last 30 s.
5. Bowl: noodles, broth, chicken, mushrooms, egg, onions, sesame, chilli, garlic oil.

VARIATIONS: (1) Spicy sesame: miso -> 1 tbsp gochujang + 1 tsp peanut butter. (2) Veggie: tofu, more mushrooms, paprika butter.

TIPS: (1) Noodles 30 s short; they finish in the broth. (2) Never hard-boil miso; whisk in off the boil. (3) Serve at once, toppings on top, nothing steams soggy."""


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    text = RECIPE.strip() + "\n"
    if not (1 <= len(text) <= 1000):
        print(f"entry length {len(text)} out of range 1-1000", file=sys.stderr)
        return 1
    if not text.strip():
        print("entry is blank", file=sys.stderr)
        return 1
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    os.chmod(path, 0o644)
    print(f"wrote {path} ({len(text)} chars)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
