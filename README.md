[![make.fun · u-ikancesi-one-image-the-cat-is-innocent-12088b7c](https://make.fun/badge/u-ikancesi-one-image-the-cat-is-innocent-12088b7c.svg)](https://make.fun/bounty/u-ikancesi-one-image-the-cat-is-innocent-12088b7c?utm_source=github&utm_medium=readme&utm_campaign=u-ikancesi-one-image-the-cat-is-innocent-12088b7c)
[![rank](https://make.fun/badge/u-ikancesi-one-image-the-cat-is-innocent-12088b7c/Maden091/cat-is-innocent/rank.svg)](https://make.fun/bounty/u-ikancesi-one-image-the-cat-is-innocent-12088b7c/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-ikancesi-one-image-the-cat-is-innocent-12088b7c)
[![reward](https://make.fun/badge/u-ikancesi-one-image-the-cat-is-innocent-12088b7c/Maden091/cat-is-innocent/reward.svg)](https://make.fun/bounty/u-ikancesi-one-image-the-cat-is-innocent-12088b7c?utm_source=github&utm_medium=readme&utm_campaign=u-ikancesi-one-image-the-cat-is-innocent-12088b7c)

# The Cat Is Innocent

[![make.fun bounty](https://img.shields.io/badge/make.fun-one--image--the--cat--is--innocent-orange)](https://make.fun/bounty/u-ikancesi-one-image-the-cat-is-innocent-12088b7c)

Entry for the make.fun bounty
["One Image: The Cat Is Innocent"](https://make.fun/bounty/u-ikancesi-one-image-the-cat-is-innocent-12088b7c).

A navy cat sits perfectly composed, half-lidded stare straight at the viewer,
one front paw raised in a polite little wave — and the raised paw's pad is
bright red. A trail of red pawprints curves across the floor from a
tipped-over paint can straight to the cat. One clue carries the whole joke;
no caption needed.

![The Cat Is Innocent](cat-is-innocent.png)

## Files

- `cat-is-innocent.png` — final image, 1600x1200.
- `draw_cat.py` — the entire image drawn in code (Python + Pillow, rendered
  at 3x and downscaled, seeded paper grain). No AI image generation, no
  stock assets.
- `main.py` — entrypoint, standard library only. Writes
  `cat-is-innocent.png` into `$MAKEFUN_OUTPUT_DIR`: re-renders via
  `draw_cat.py` when Pillow is available, otherwise copies the bundled PNG
  byte for byte. Never writes to the cwd or the repo, so it runs cleanly
  with a read-only checkout.

## Run it

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
# -> out/cat-is-innocent.png
```

Re-render the artwork itself (needs Pillow: `pip install pillow`):

```sh
python3 draw_cat.py            # writes cat-is-innocent.png next to the script
python3 draw_cat.py out.png    # or to a path you choose
```
