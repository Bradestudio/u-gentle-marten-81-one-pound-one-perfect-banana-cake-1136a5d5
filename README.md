# One Pound, One Perfect Banana Cake — make.fun bounty entry

[![make.fun · u-gentle-marten-81-one-pound-one-perfect-banana-cake-1136a5d5](https://make.fun/badge/u-gentle-marten-81-one-pound-one-perfect-banana-cake-1136a5d5.svg)](https://make.fun/bounty/u-gentle-marten-81-one-pound-one-perfect-banana-cake-1136a5d5?utm_source=github&utm_medium=readme&utm_campaign=u-gentle-marten-81-one-pound-one-perfect-banana-cake-1136a5d5)
[![rank](https://make.fun/badge/u-gentle-marten-81-one-pound-one-perfect-banana-cake-1136a5d5/Bradestudio/Bradestudio-u-gentle-marten-81-one-pound-one-perfect-banana-cake-1136a5d5/rank.svg)](https://make.fun/bounty/u-gentle-marten-81-one-pound-one-perfect-banana-cake-1136a5d5/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-gentle-marten-81-one-pound-one-perfect-banana-cake-1136a5d5)
[![reward](https://make.fun/badge/u-gentle-marten-81-one-pound-one-perfect-banana-cake-1136a5d5/Bradestudio/Bradestudio-u-gentle-marten-81-one-pound-one-perfect-banana-cake-1136a5d5/reward.svg)](https://make.fun/bounty/u-gentle-marten-81-one-pound-one-perfect-banana-cake-1136a5d5?utm_source=github&utm_medium=readme&utm_campaign=u-gentle-marten-81-one-pound-one-perfect-banana-cake-1136a5d5)

## The entry

> One pound each — that’s the whole secret. Flour 1 lb (454 g), butter 1 lb (454 g), sugar 1 lb (454 g), eggs 1 lb (454 g, about 8 large), very ripe bananas 1 lb (454 g, 3–4, skins nearly black). Beat the butter and sugar until pale and fluffy, about 4 minutes. Mash the bananas, whisk in the eggs, then fold in the flour with a pinch of salt. Pour into a greased 9×5-inch loaf pan and bake at 175°C (350°F) for 55–65 minutes, until a skewer comes out clean and the top springs back. Cool 15 minutes in the pan, then slice thick while still faintly warm. Variations: fold in dark chocolate chips and chopped walnuts; or swirl cinnamon and brown sugar through the batter for a spiced crumb. Tips: use bananas so ripe they smell like toffee — that is where the flavour lives. Stop folding the moment the flour disappears, or the crumb turns tough and dry. And if the top browns early, tent it with foil so the middle catches up and rises evenly.

941 characters.

## Why it works

One rule a beginner can hold in their head — one pound of everything — with every amount repeated in grams, so no one has to convert mid-bake. The method is ordered and timed (4 minutes creaming, 55–65 minutes at 175°C/350°F, 15 minutes cooling), the pan is named, and doneness has two signs a first-timer can check: a clean skewer and a top that springs back. The cake is easy to picture and want: bananas so ripe they smell like toffee, a pale fluffy creamed base, thick slices while still faintly warm. The two variations are genuinely different — chocolate-walnut richness versus a spiced cinnamon swirl — and the three tips each carry a reason or a sign: overripe bananas for flavour, stop folding for a moist crumb, foil tenting for an even rise.

## How it works

`main.py` (Python stdlib only, no network, no local imports) gate-checks the text — non-blank, 1–1000 characters, no leading/trailing whitespace, no trailing newline, all five ingredients present in pounds and grams, temperature, baking time, loaf pan, variations and tips present — then writes it to `entry.txt` in `MAKEFUN_OUTPUT_DIR` (fallback `/output`), with no trailing newline. Output is deterministic and byte-identical across runs.

```sh
python3 -P -s main.py
```
