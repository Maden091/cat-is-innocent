#!/usr/bin/env python3
"""Draw "The Cat Is Innocent" — one frame, one clue, no caption.

The gag: a navy cat sits upright and unbothered, eyelids at half mast,
staring straight at whoever just walked in. One front paw is raised in a
small polite wave. That paw's pad is bright red, and a short trail of red
pawprints leads across the floorboards from a tipped-over paint can to
exactly where the cat is sitting. The cat, clearly, has done nothing.

Everything is shapes on a canvas (Pillow) — no generated imagery, no stock
assets. The scene is painted at triple size and shrunk with Lanczos so the
edges stay clean, then a whisper of seeded grain is mixed in so the flat
colour fields read as print rather than vector fill. Final PNG: 1600x1200.

render(path) writes only to the path it is handed, which matters in the
make.fun grader where the repo and cwd are read-only and the single
writable place is $MAKEFUN_OUTPUT_DIR.

Standalone use:
    python3 draw_cat.py            # cat-is-innocent.png beside this file
    python3 draw_cat.py out.png    # wherever you point it
"""
import os
import sys

# Palette. Cream room, navy cat, one loud red doing all the storytelling.
CREAM = (244, 234, 216)        # wall
FLOOR = (227, 211, 184)        # floorboards
SKIRTING = (203, 184, 150)     # baseboard strip
NAVY = (30, 42, 68)            # cat
NAVY_DEEP = (22, 32, 54)       # pupils, mouth, toe lines
NAVY_LIT = (38, 52, 82)        # the planted front leg, a touch lighter
PAPER = (247, 240, 223)        # eye whites, can label stripe
PAINT = (230, 59, 46)          # the evidence
PAINT_DEEP = (194, 46, 34)     # paint in shadow / pooled paint
TIN = (168, 176, 184)          # can body
TIN_DARK = (124, 134, 143)     # can ends and rim
TIN_INNER = (58, 64, 74)       # inside of the open mouth
EAR_PINK = (214, 164, 150)
NOSE_PINK = (198, 120, 110)

WIDTH, HEIGHT = 1600, 1200
SCALE = 3                      # supersampling factor


def render(output_path):
    """Paint the scene and save it as a PNG at output_path. Needs Pillow."""
    import math
    import random

    from PIL import Image, ImageDraw

    S = SCALE
    canvas = Image.new("RGB", (WIDTH * S, HEIGHT * S), CREAM)
    pen = ImageDraw.Draw(canvas, "RGBA")

    # -- tiny helpers so the scene code below reads in final-image pixels --
    def rect(x0, y0, x1, y1):
        return [x0 * S, y0 * S, x1 * S, y1 * S]

    def blob(cx, cy, rx, ry, fill):
        """Filled ellipse centred on (cx, cy)."""
        pen.ellipse(rect(cx - rx, cy - ry, cx + rx, cy + ry), fill=fill)

    def stroke(points, fill, width):
        pen.line([(x * S, y * S) for x, y in points],
                 fill=fill, width=width * S, joint="curve")

    def poly(points, fill):
        pen.polygon([(x * S, y * S) for x, y in points], fill=fill)

    def pawprint(cx, cy, size, angle_deg, alpha):
        """A single paint pawprint, toes pointing along the direction of
        travel. Drawn on its own layer so it can be rotated cleanly."""
        layer = Image.new("RGBA", (size * 2 * S, size * 2 * S), (0, 0, 0, 0))
        lp = ImageDraw.Draw(layer)
        c = size * S
        colour = PAINT + (alpha,)
        # heel pad, low and wide
        lp.ellipse([c - 0.34 * size * S, c - 0.05 * size * S,
                    c + 0.34 * size * S, c + 0.42 * size * S], fill=colour)
        # four toe beans in an arc above it
        toes = [(-0.42, -0.34, 0.15), (-0.15, -0.48, 0.16),
                (0.15, -0.48, 0.16), (0.42, -0.34, 0.15)]
        for dx, dy, r in toes:
            lp.ellipse([c + (dx - r) * size * S, c + (dy - r) * size * S,
                        c + (dx + r) * size * S, c + (dy + r) * size * S],
                       fill=colour)
        layer = layer.rotate(angle_deg, resample=Image.BICUBIC, expand=False)
        canvas.paste(layer, (int((cx - size) * S), int((cy - size) * S)), layer)

    # ------------------------------------------------------------------ room
    pen.rectangle(rect(0, 880, WIDTH, HEIGHT), fill=FLOOR)
    pen.rectangle(rect(0, 856, WIDTH, 880), fill=SKIRTING)
    # soft shadows grounding the cat and the can
    blob(1030, 1035, 330, 42, (0, 0, 0, 36))
    blob(290, 1098, 230, 30, (0, 0, 0, 30))

    # ----------------------------------------------------------------- spill
    # The puddle goes down BEFORE the can so the can body overlaps where the
    # paint comes from: it reads as flowing out from under the mouth's lower
    # lip and spreading right, widening as it travels. (An earlier draft put
    # a red disc over the can and the joke died on the spot.)
    puddle_lobes = [(430, 1092, 78, 19), (520, 1104, 118, 27),
                    (622, 1112, 96, 23), (688, 1116, 48, 15),
                    (470, 1078, 60, 14)]
    for cx, cy, rx, ry in puddle_lobes:
        blob(cx, cy, rx, ry, PAINT)
    blob(566, 1113, 58, 11, PAINT_DEEP)                # deeper pool mid-spill
    splatter = [(742, 1102, 9), (716, 1136, 6), (640, 1144, 7),
                (520, 1142, 5), (762, 1128, 5)]
    for x, y, r in splatter:
        blob(x, y, r, r * 0.65, PAINT)

    # -------------------------------------------------------------- paint can
    # On its side, axis tilted so the mouth (right) sits lower than the base
    # (left) — that tilt is why the paint is leaving. Built from explicit
    # polygons rather than a rotated upright can, so mouth, lip and puddle
    # actually meet.
    poly([(112, 908), (382, 928), (382, 1088), (112, 1068)], TIN)      # body
    poly([(196, 914), (300, 922), (300, 1082), (196, 1074)], PAINT)     # label
    poly([(232, 917), (264, 919), (264, 1079), (232, 1077)], PAPER)     # stripe
    blob(112, 988, 30, 80, TIN_DARK)                                    # base
    blob(112, 988, 19, 64, (150, 160, 170))
    blob(382, 1008, 40, 80, TIN_DARK)                                   # rim
    blob(384, 1008, 30, 68, TIN_INNER)                                  # throat
    # Paint still inside only fills the mouth up to the lip line: an ellipse
    # mask with everything above the paint level cut away.
    mask = Image.new("L", (90 * S, 160 * S), 0)
    mask_pen = ImageDraw.Draw(mask)
    mask_pen.ellipse([15 * S, 12 * S, 75 * S, 148 * S], fill=255)
    mask_pen.rectangle([0, 0, 90 * S, 94 * S], fill=0)
    pooled = Image.new("RGBA", (90 * S, 160 * S), PAINT_DEEP + (255,))
    canvas.paste(pooled, (int(339 * S), int(928 * S)), mask)
    # A low, wide tongue of paint sliding over the lower lip into the puddle.
    poly([(374, 1060), (404, 1068), (436, 1092),
          (450, 1106), (398, 1108), (386, 1088)], PAINT)
    blob(416, 1098, 36, 11, PAINT)                      # weld tongue to puddle

    # ---------------------------------------------------------- pawprint trail
    # Three prints on a shallow quadratic curve from the puddle's edge to the
    # cat, alternating left/right of the path like actual steps, fading a
    # fraction as the paint runs out.
    start, control, end = (724, 1104), (796, 1152), (852, 1108)
    for step, t in enumerate((0.02, 0.5, 0.98)):
        x = (1 - t) ** 2 * start[0] + 2 * (1 - t) * t * control[0] + t ** 2 * end[0]
        y = (1 - t) ** 2 * start[1] + 2 * (1 - t) * t * control[1] + t ** 2 * end[1]
        dx = 2 * (1 - t) * (control[0] - start[0]) + 2 * t * (end[0] - control[0])
        dy = 2 * (1 - t) * (control[1] - start[1]) + 2 * t * (end[1] - control[1])
        heading = math.degrees(math.atan2(dx, -dy))
        offset = 20 if step % 2 == 0 else -20
        nx, ny = -dy, dx
        norm = math.hypot(nx, ny)
        pawprint(x + offset * nx / norm,
                 y + offset * ny / norm * 0.35,
                 47, -heading, alpha=245 - step * 5)

    # -------------------------------------------------------------------- cat
    CX = 1060  # cat centre line; everything feline hangs off this
    # Tail sweeps around the right side and the tip comes to rest in front.
    stroke([(CX + 200, 990), (CX + 272, 1046), (CX + 130, 1084),
            (CX - 60, 1088), (CX - 196, 1062)], NAVY, 38)
    blob(CX - 202, 1060, 24, 21, NAVY)
    # Haunches, then the pear-shaped body over them.
    blob(CX - 168, 950, 112, 100, NAVY)
    blob(CX + 168, 950, 112, 100, NAVY)
    pen.ellipse(rect(CX - 208, 470, CX + 208, 1045), fill=NAVY)
    # Planted front leg (viewer's right): straight, neat, toe lines drawn in.
    pen.rounded_rectangle(rect(CX + 44, 700, CX + 106, 1012),
                          radius=30 * S, fill=NAVY_LIT)
    blob(CX + 75, 1018, 48, 29, NAVY_LIT)
    stroke([(CX + 58, 1002), (CX + 58, 1028)], NAVY_DEEP, 5)
    stroke([(CX + 92, 1002), (CX + 92, 1028)], NAVY_DEEP, 5)
    # The other front leg reaches out to the left, paw raised mid-wave.
    stroke([(CX - 118, 735), (CX - 238, 712)], NAVY, 68)
    blob(CX - 118, 735, 38, 38, NAVY)
    # Ears with pink inners.
    for side in (-1, 1):
        poly([(CX + side * 150, 268), (CX + side * 196, 108),
              (CX + side * 52, 196)], NAVY)
        poly([(CX + side * 138, 238), (CX + side * 168, 152),
              (CX + side * 82, 200)], EAR_PINK)
    blob(CX, 372, 198, 182, NAVY)                       # head
    # Half-lidded eyes: cream almond, navy lid dropped over the top half,
    # one calm pupil each. This expression is carrying the whole defence.
    for side in (-1, 1):
        ex = CX + side * 82
        blob(ex, 368, 56, 40, PAPER)
        pen.pieslice(rect(ex - 58, 326, ex + 58, 412),
                     start=180, end=360, fill=NAVY)
        pen.rectangle(rect(ex - 58, 326, ex + 58, 356), fill=NAVY)
        blob(ex, 382, 13, 17, NAVY_DEEP)
        stroke([(ex - 56, 362), (ex + 56, 362)], NAVY_DEEP, 7)
    # Small nose, flat unimpressed mouth.
    poly([(CX - 17, 432), (CX + 17, 432), (CX, 452)], NOSE_PINK)
    stroke([(CX, 452), (CX, 466)], NAVY_DEEP, 5)
    pen.arc(rect(CX - 34, 448, CX, 482), start=20, end=150,
            fill=NAVY_DEEP, width=5 * S)
    pen.arc(rect(CX, 448, CX + 34, 482), start=30, end=160,
            fill=NAVY_DEEP, width=5 * S)
    # Whiskers, faint against the navy.
    for side in (-1, 1):
        for dy, tilt in ((-14, -16), (2, 0), (18, 16)):
            stroke([(CX + side * 95, 438 + dy),
                    (CX + side * 235, 438 + dy + tilt)],
                   PAPER + (150,), 4)
    # And finally the raised paw itself, pad to the viewer: red heel, red
    # toe beans, one slow drip. Case closed, whatever the cat says.
    px, py = CX - 272, 700
    blob(px, py, 62, 68, NAVY)
    blob(px, py + 16, 36, 30, PAINT)
    for dx, dy in ((-42, -34), (-15, -50), (15, -50), (42, -34)):
        blob(px + dx, py + dy, 15, 19, PAINT)
    blob(px - 6, py + 86, 8, 13, PAINT)

    # ----------------------------------------------------------------- finish
    image = canvas.resize((WIDTH, HEIGHT), Image.LANCZOS)
    # Seeded grain, mixed in at 2.5%, so the flats feel printed.
    rng = random.Random(7)
    grain_bytes = bytes(128 + rng.randint(-22, 22)
                        for _ in range(WIDTH * HEIGHT))
    grain = Image.frombytes("L", (WIDTH, HEIGHT), grain_bytes)
    image = Image.blend(image, Image.merge("RGB", (grain, grain, grain)), 0.025)
    image = image.quantize(colors=256, method=Image.MEDIANCUT)
    image.save(output_path, format="PNG")
    return output_path


def default_target():
    """Where a bare `python3 draw_cat.py` should put the picture."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out_dir:
        return os.path.join(out_dir, "cat-is-innocent.png")
    beside = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(beside, "cat-is-innocent.png")


if __name__ == "__main__":
    target = sys.argv[1] if len(sys.argv) > 1 else default_target()
    os.makedirs(os.path.dirname(os.path.abspath(target)), exist_ok=True)
    render(target)
    print("saved", target)
