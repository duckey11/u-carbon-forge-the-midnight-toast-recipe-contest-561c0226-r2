#!/usr/bin/env python3
"""Midnight Soy-Honey Butter Toast: a 4-minute late-night recipe.

Writes a single toast recipe to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output/entry.txt). Fully deterministic: no randomness,
no clock, no network, no reads outside this repository.
"""

import os

ENTRY = """Midnight Soy-Honey Butter Toast: salty-sweet glaze, sesame crunch, 4 minutes

One thick slice of white bread, four pantry staples, one craving fixed in four minutes. Melt 1 tablespoon salted butter in a pan over medium heat and fry the bread golden-crisp on both sides. Stir 1 teaspoon soy sauce into 1 teaspoon honey and pour over the hot toast: it sizzles into a sticky, salty-sweet glaze. Scatter 1 teaspoon toasted sesame seeds on top; eat at once, edges still crackling. Japanese-style umami glaze on buttered toast, no special tools, beginner friendly.
"""


def main():
    # $MAKEFUN_OUTPUT_DIR is a directory; default /output.
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    entry_path = os.path.join(output_dir, "entry.txt")
    os.makedirs(output_dir, exist_ok=True)
    with open(entry_path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(entry_path, 0o644)


if __name__ == "__main__":
    main()
