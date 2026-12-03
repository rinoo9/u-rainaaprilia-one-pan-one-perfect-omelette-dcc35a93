#!/usr/bin/env python3
"""One Pan, One Perfect Omelette.

Writes one complete omelette recipe as plain text to /output/entry.txt.
Deterministic: the entry is a fixed string; running this program twice
produces byte-identical output.
"""

import os

ENTRY = """ONE PAN, ONE PERFECT OMELETTE

YOU NEED: 3 large eggs; 1 tbsp butter; 2 tbsp grated Gruyere; 1 tbsp chives; 1/4 tsp salt; pinch of pepper; 1 tbsp cold water.

1. Whisk eggs, salt, pepper and water 30 seconds until smooth, no streaks.
2. Melt butter in an 8-inch pan over medium heat, 1 minute, until foaming - never brown.
3. Pour in eggs; stir slowly 20 seconds, pulling set edges to the center, until soft curds form.
4. When the top is glossy but the base is set, about 40 seconds, scatter cheese and chives over one half; low heat.
5. Fold the empty half over, slide onto a warm plate, rest 30 seconds. Eat at once.

VARIATIONS: Mushroom & thyme - saute 4 sliced mushrooms in butter 3 minutes first. Smoked salmon & dill - swap cheese for 2 tbsp cream cheese and 30 g smoked salmon.

TIPS: 1) Cold water makes steam that keeps it fluffy. 2) Take the pan off the heat while the top still shines - leftover heat finishes it. 3) Gentle heat makes gold; fierce heat makes rubber.
"""


def main() -> None:
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)
    print(f"wrote {path}: {len(ENTRY)} characters")


if __name__ == "__main__":
    main()
