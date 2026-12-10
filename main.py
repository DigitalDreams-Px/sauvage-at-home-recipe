#!/usr/bin/env python3
"""Sauvage at Home: one DIY inspired-by fragrance recipe.

Writes the recipe to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output).
Python standard library only.
"""

import os

# Sealed gate: entry.txt must be 1-1000 UTF-8 chars. Keep the recipe tight.
ENTRY = """Sauvage at Home - DIY Inspired-By EDT (50 ml, 20%)

Concentrate (10 ml): Calabrian bergamot oil 1.8 ml; Sichuan pepper CO2 extract 0.4 ml; lavender oil 1.2 ml; star anise oil 0.3 ml; ambroxan 0.6 g (10% in DPG); vanilla absolute 0.8 ml; cedarwood oil 0.5 ml; vetiver oil 0.3 ml; Iso E Super 1.5 ml; DPG to 10 ml.

Method: 1. Dissolve ambroxan in warm DPG. 2. Add base notes (vanilla, cedar, vetiver, Iso E Super), stir. 3. Add heart notes (lavender, star anise, pepper), then top note (bergamot). 4. Macerate sealed in the dark 4 weeks, shaking weekly. 5. Dilute: 10 ml concentrate + 40 ml perfumer's alcohol (190 proof) = 50 ml EDT. Rest 48 h, chill-filter, bottle in amber glass.

Safety: patch-test diluted scent on inner arm 24 h before wearing; alcohol is flammable, keep away from flame; blend with ventilation; never apply undiluted oils; store cool and dark, away from children; bergamot is phototoxic, avoid sun on sprayed skin.
"""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
