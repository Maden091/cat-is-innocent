[![make.fun · u-ikancesi-one-image-the-cat-is-innocent-12088b7c](https://make.fun/badge/u-ikancesi-one-image-the-cat-is-innocent-12088b7c.svg)](https://make.fun/bounty/u-ikancesi-one-image-the-cat-is-innocent-12088b7c?utm_source=github&utm_medium=readme&utm_campaign=u-ikancesi-one-image-the-cat-is-innocent-12088b7c)
[![rank](https://make.fun/badge/u-ikancesi-one-image-the-cat-is-innocent-12088b7c/Maden091/cat-is-innocent/rank.svg)](https://make.fun/bounty/u-ikancesi-one-image-the-cat-is-innocent-12088b7c/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-ikancesi-one-image-the-cat-is-innocent-12088b7c)
[![reward](https://make.fun/badge/u-ikancesi-one-image-the-cat-is-innocent-12088b7c/Maden091/cat-is-innocent/reward.svg)](https://make.fun/bounty/u-ikancesi-one-image-the-cat-is-innocent-12088b7c?utm_source=github&utm_medium=readme&utm_campaign=u-ikancesi-one-image-the-cat-is-innocent-12088b7c)

# The Cat Is Innocent

[![make.fun bounty](https://img.shields.io/badge/make.fun-one--image--the--cat--is--innocent-orange)](https://make.fun/bounty/u-ikancesi-one-image-the-cat-is-innocent-12088b7c)

My entry for the make.fun bounty
["One Image: The Cat Is Innocent"](https://make.fun/bounty/u-ikancesi-one-image-the-cat-is-innocent-12088b7c).

A navy cat sits upright and perfectly composed, half-lidded eyes locked on
the viewer, one front paw lifted in a polite little wave. The raised paw's
pad is bright red. Behind it, a trail of red pawprints crosses the floor
from a tipped-over paint can straight to the cat. That single clue is the
whole joke, so there is no caption.

![The Cat Is Innocent](cat-is-innocent.png)

## What's in here

- `cat-is-innocent.png` — the finished picture, 1600x1200.
- `draw_cat.py` — the drawing itself, written as code (Python + Pillow).
  Painted at 3x and downscaled, with a little seeded paper grain so the
  flat colours feel printed. No AI image generation, no stock assets.
- `main.py` — the entrypoint, standard library only. It writes
  `cat-is-innocent.png` into `$MAKEFUN_OUTPUT_DIR` and nothing anywhere
  else, so it runs happily from a read-only checkout. With Pillow present
  it re-renders the scene; without Pillow it writes out the bundled PNG,
  which is the identical image.

## Running it

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
# -> out/cat-is-innocent.png
```

To repaint the artwork itself (needs Pillow: `pip install pillow`):

```sh
python3 draw_cat.py            # writes cat-is-innocent.png next to the script
python3 draw_cat.py out.png    # or to a path you choose
```
