"""One Pound, One Perfect Banana Cake — make.fun bounty entry.

Writes one classic banana cake recipe (~950 chars) to entry.txt in
MAKEFUN_OUTPUT_DIR (fallback /output). Stdlib only, no network,
deterministic: the same bytes on every run.

One pound each of flour, butter, sugar, eggs and very ripe bananas,
every amount repeated in grams; mixing and baking steps with times
and temperatures; two variation ideas; three fail-proof tips for a
moist crumb, an even rise and a banana flavour that comes through.
"""

import os
import sys

ENTRY = (
    "One pound each \u2014 that\u2019s the whole secret. Flour 1 lb (454 g), "
    "butter 1 lb (454 g), sugar 1 lb (454 g), eggs 1 lb (454 g, about "
    "8 large), very ripe bananas 1 lb (454 g, 3\u20134, skins nearly black). "
    "Beat the butter and sugar until pale and fluffy, about 4 minutes. "
    "Mash the bananas, whisk in the eggs, then fold in the flour with a "
    "pinch of salt. Pour into a greased 9\u00d75-inch loaf pan and bake at "
    "175\u00b0C (350\u00b0F) for 55\u201365 minutes, until a skewer comes out "
    "clean and the top springs back. Cool 15 minutes in the pan, then "
    "slice thick while still faintly warm. Variations: fold in dark "
    "chocolate chips and chopped "
    "walnuts; or swirl cinnamon and brown sugar through the batter for a "
    "spiced crumb. Tips: use bananas so ripe they smell like toffee "
    "\u2014 that is where the flavour lives. Stop folding the moment the "
    "flour disappears, or the crumb turns tough and dry. And if the top "
    "browns early, tent it with foil so the middle catches up and rises "
    "evenly."
)


def main():
    text = ENTRY
    if not text or not text.strip():
        sys.exit("entry text is blank")
    if text != text.strip():
        sys.exit("entry must not start or end with whitespace")
    if text.endswith("\n"):
        sys.exit("entry must not end with a trailing newline")
    if not 1 <= len(text) <= 1000:
        sys.exit("entry must be 1-1000 characters, got %d" % len(text))
    for ingredient in ("Flour 1 lb (454 g)", "butter 1 lb (454 g)",
                       "sugar 1 lb (454 g)", "eggs 1 lb (454 g",
                       "bananas 1 lb (454 g"):
        if ingredient not in text:
            sys.exit("entry is missing ingredient: %s" % ingredient)
    for required in ("175\u00b0C (350\u00b0F)", "55\u201365 minutes",
                     "loaf pan", "Variations:", "Tips:"):
        if required not in text:
            sys.exit("entry is missing required element: %s" % required)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    data = text.encode("utf-8")
    with open(path, "wb") as fh:
        fh.write(data)
    # Re-read and verify the file is exactly the gated text, no newline.
    with open(path, "rb") as fh:
        written = fh.read()
    if written != data:
        sys.exit("entry.txt does not match the gated text")
    print("wrote %s (%d chars, %d bytes)"
          % (path, len(text), len(data)))


if __name__ == "__main__":
    main()
