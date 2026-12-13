# The Red Carpet Was Already There
[![make.fun · u-ikancesi-one-image-the-cat-is-innocent-12088b7c](https://make.fun/badge/u-ikancesi-one-image-the-cat-is-innocent-12088b7c.svg)](https://make.fun/bounty/u-ikancesi-one-image-the-cat-is-innocent-12088b7c?utm_source=github&utm_medium=readme&utm_campaign=u-ikancesi-one-image-the-cat-is-innocent-12088b7c)
[![rank](https://make.fun/badge/u-ikancesi-one-image-the-cat-is-innocent-12088b7c/Saycho224/u-ikancesi-one-image-the-cat-is-innocent-12088b7c/rank.svg)](https://make.fun/bounty/u-ikancesi-one-image-the-cat-is-innocent-12088b7c/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-ikancesi-one-image-the-cat-is-innocent-12088b7c)
[![reward](https://make.fun/badge/u-ikancesi-one-image-the-cat-is-innocent-12088b7c/Saycho224/u-ikancesi-one-image-the-cat-is-innocent-12088b7c/reward.svg)](https://make.fun/bounty/u-ikancesi-one-image-the-cat-is-innocent-12088b7c?utm_source=github&utm_medium=readme&utm_campaign=u-ikancesi-one-image-the-cat-is-innocent-12088b7c)

A single-frame, text-free image for the make.fun "The cat is innocent" bounty.
A prim orange tabby sits perfectly upright and composed, eyes half-closed,
at the end of a long red-carpet-style runway of fully unrolled white toilet
paper stretching toward the viewer. One strip is draped over its head like an
elegant scarf, and the empty cardboard roll lies beside it. The pose says
innocent; the evidence says otherwise.

## Run

```sh
python3 main.py
```

Writes `entry.png` (1024x1024 PNG, under 1 MiB) to `$MAKEFUN_OUTPUT_DIR`,
or to `/output` when that variable is not set. The program validates the PNG
signature, file size, and IHDR dimensions before and after copying, and
fails loudly if anything is out of spec.
