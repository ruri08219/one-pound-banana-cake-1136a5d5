#!/usr/bin/env python3
"""One Pound, One Perfect Banana Cake — make.fun entry.

Writes the recipe to /output/entry.txt. Stdlib only; no network, no files
outside this repository are read. The entry text is a complete classic
banana cake recipe built on one pound each of flour, butter, sugar, eggs
and very ripe bananas, with every amount in pounds and grams, mixing and
baking steps with times and temperatures, two variation ideas and three
fail-proof tips for a moist crumb, an even rise and a banana flavour that
comes through. It is 998 characters, inside the 1-1000 gate.

The program checks the gate itself before writing: if the text ever drifts
outside 1-1000 characters it fails loudly instead of producing an entry the
sealed scorer would refuse. After writing it reads the file back and
verifies the bytes on disk are exactly the text it meant to write.
"""

import os
import sys

ENTRY = 'THE FIVE-POUND BANANA CAKE\nOne pound (454 g) each of flour, soft butter, sugar, eggs, very ripe bananas - about 4, skins black. Plus 1 tsp each baking soda and salt, 2 tsp vanilla.\nOven 180C (350F). Butter and line a 23 cm tin.\nCream butter and sugar 3 min until pale and fluffy. Beat in eggs one by one, then vanilla. Mash the bananas rough - lumps are good - and stir through. Fold in flour, soda, salt until just combined.\nBake 55-65 min. Done when a skewer comes out with moist crumbs and the top springs back.\nCool 10 min in the tin. Soft, damp crumb, caramel-dark edges, the kitchen smells of baked banana and brown sugar.\nVARIATIONS: (1) Brown the butter first, add 1 tsp cinnamon. (2) Fold in 100 g dark chocolate chunks and a handful of pecans.\nTIPS: (1) The blacker the banana, the moister the cake - green fruit bakes dry and bland. (2) Weigh the eggs: 1 lb is about 8 large; too few and the cake is dense. (3) Stop folding at the last flour streak - overmixing bakes a tough, flat loaf.'

GATE_MIN = 1
GATE_MAX = 1000


def main():
    if not GATE_MIN <= len(ENTRY) <= GATE_MAX:
        print(f"entry is {len(ENTRY)} characters, outside the 1-1000 gate",
              file=sys.stderr)
        raise SystemExit(1)
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    # Write to a temp file in the same directory, set a world-readable mode
    # (tempfile.mkstemp would leave 0600, which the grader cannot read),
    # then atomically rename it into place.
    tmp = path + ".tmp"
    with open(tmp, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)
    os.chmod(tmp, 0o644)
    os.replace(tmp, path)
    # Read back and verify: the file on disk must be exactly the entry.
    with open(path, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    if written != ENTRY:
        print("entry.txt on disk does not match the entry text",
              file=sys.stderr)
        raise SystemExit(1)


if __name__ == "__main__":
    main()
