#!/usr/bin/env python3
"""The Cat Is Innocent — single-frame joke, drawn entirely in code (Pillow).

Concept: a navy cat sits perfectly composed, half-lidded stare at the viewer,
one front paw raised in a polite little wave. The raised paw's pad is bright
red. A trail of red pawprints curves across the floor from a tipped-over paint
can straight to the cat. One clue carries the whole joke; no caption.

Rendered at 3x and downscaled for clean edges. Output: 1600x1200 PNG.
No AI image generation, no stock assets, no paid services.

render(output_path) writes ONLY to the path it is given (the grader passes a
path inside $MAKEFUN_OUTPUT_DIR; the repo and cwd may be read-only).
Run directly to re-render next to this script, or pass a target path:
    python3 draw_cat.py [output.png]
"""
import os
import sys


def render(output_path):
    """Draw the image and save it to output_path. Requires Pillow."""
    import math
    import random
    from PIL import Image, ImageDraw, ImageFilter

    S = 3                      # supersample factor
    W, H = 1600, 1200          # final size
    img = Image.new("RGB", (W * S, H * S), (244, 234, 216))
    d = ImageDraw.Draw(img, "RGBA")

    CREAM   = (244, 234, 216)
    FLOOR   = (227, 211, 184)
    BASE    = (203, 184, 150)
    NAVY    = (30, 42, 68)
    NAVY_D  = (22, 32, 54)
    CREAM_D = (247, 240, 223)
    RED     = (230, 59, 46)
    RED_D   = (194, 46, 34)
    GREY    = (168, 176, 184)
    GREY_D  = (124, 134, 143)
    NOSE    = (198, 120, 110)


    def box(x0, y0, x1, y1):
        return [x0 * S, y0 * S, x1 * S, y1 * S]


    def ell(cx, cy, rx, ry, fill, outline=None, width=1):
        d.ellipse(box(cx - rx, cy - ry, cx + rx, cy + ry),
                  fill=fill, outline=outline, width=width * S)


    def rrect(x0, y0, x1, y1, r, fill):
        d.rounded_rectangle(box(x0, y0, x1, y1), radius=r * S, fill=fill)


    def line(pts, fill, width):
        d.line([(x * S, y * S) for x, y in pts], fill=fill, width=width * S,
               joint="curve")


    def pawprint(cx, cy, size, angle_deg, alpha=255):
        """One paint pawprint: main pad + four toes, rotated to walking direction."""
        layer = Image.new("RGBA", (size * 2 * S, size * 2 * S), (0, 0, 0, 0))
        ld = ImageDraw.Draw(layer)
        c = size * S
        col = RED + (alpha,)
        # main pad
        ld.ellipse([c - 0.34 * size * S, c - 0.05 * size * S,
                    c + 0.34 * size * S, c + 0.42 * size * S], fill=col)
        # toes
        for dx, dy, r in [(-0.42, -0.34, 0.15), (-0.15, -0.48, 0.16),
                          (0.15, -0.48, 0.16), (0.42, -0.34, 0.15)]:
            ld.ellipse([c + (dx - r) * size * S, c + (dy - r) * size * S,
                        c + (dx + r) * size * S, c + (dy + r) * size * S], fill=col)
        layer = layer.rotate(angle_deg, resample=Image.BICUBIC, expand=False)
        img.paste(layer, (int((cx - size) * S), int((cy - size) * S)), layer)


    # ---------------------------------------------------------------- room
    d.rectangle(box(0, 880, W, H), fill=FLOOR)                 # floor
    d.rectangle(box(0, 856, W, 880), fill=BASE)                # baseboard
    # soft contact shadow under cat and can
    ell(1030, 1035, 330, 42, (0, 0, 0, 36))
    ell(290, 1098, 230, 30, (0, 0, 0, 30))

    # ---------------------------------------------------------------- puddle
    # Organic spill ON THE FLOOR, drawn BEFORE the can so the can body overlaps
    # its origin: the paint visibly flows out from under the mouth's lower lip
    # and spreads right, widening as it goes. Never a disc over the can.
    for cx, cy, rx, ry in [(430, 1092, 78, 19), (520, 1104, 118, 27),
                           (622, 1112, 96, 23), (688, 1116, 48, 15),
                           (470, 1078, 60, 14)]:
        ell(cx, cy, rx, ry, RED)
    ell(566, 1113, 58, 11, RED_D)                       # deeper middle
    for x, y, r in [(742, 1102, 9), (716, 1136, 6), (640, 1144, 7),
                    (520, 1142, 5), (762, 1128, 5)]:
        ell(x, y, r, r * 0.65, RED)                     # splatter on the floor

    # ---------------------------------------------------------------- paint can
    # Lying on its side, axis tilted so the mouth (right) sits lower than the
    # base (left): paint runs out of the mouth toward the puddle. Explicit
    # geometry instead of a rotated upright can, so mouth, lip and puddle meet.
    # body: trapezoid sloping down toward the mouth
    d.polygon([(112 * S, 908 * S), (382 * S, 928 * S),
               (382 * S, 1088 * S), (112 * S, 1068 * S)], fill=GREY)
    # label bands wrapped around the body (vertical, following the tilt)
    d.polygon([(196 * S, 914 * S), (300 * S, 922 * S),
               (300 * S, 1082 * S), (196 * S, 1074 * S)], fill=RED)
    d.polygon([(232 * S, 917 * S), (264 * S, 919 * S),
               (264 * S, 1079 * S), (232 * S, 1077 * S)], fill=CREAM_D)
    # base end (left), slightly darker
    ell(112, 988, 30, 80, GREY_D)
    ell(112, 988, 19, 64, (150, 160, 170))
    # mouth rim (right): outer rim, dark interior, paint pooled at the bottom
    ell(382, 1008, 40, 80, GREY_D)
    ell(384, 1008, 30, 68, (58, 64, 74))                # shadowed interior
    # paint inside the mouth only fills the lower part, level with the lip:
    # inner ellipse clipped to below the paint line
    mask = Image.new("L", (90 * S, 160 * S), 0)
    ImageDraw.Draw(mask).ellipse([15 * S, 12 * S, 75 * S, 148 * S], fill=255)
    ImageDraw.Draw(mask).rectangle([0, 0, 90 * S, 94 * S], fill=0)
    paint_in = Image.new("RGBA", (90 * S, 160 * S), RED_D + (255,))
    img.paste(paint_in, (int(339 * S), int(928 * S)), mask)
    # spill tongue: paint flowing over the lower lip down into the puddle,
    # kept low and wide so it reads as a pour, not a blob on the can
    d.polygon([(374 * S, 1060 * S), (404 * S, 1068 * S), (436 * S, 1092 * S),
               (450 * S, 1106 * S), (398 * S, 1108 * S), (386 * S, 1088 * S)],
              fill=RED)
    ell(416, 1098, 36, 11, RED)                         # merges tongue + puddle

    # ---------------------------------------------------------------- pawprint trail
    # Quadratic bezier from the puddle's right edge toward the cat.
    p0, pc, p1 = (724, 1104), (796, 1152), (852, 1108)
    for i, t in enumerate([0.02, 0.5, 0.98]):
        x = (1 - t) ** 2 * p0[0] + 2 * (1 - t) * t * pc[0] + t ** 2 * p1[0]
        y = (1 - t) ** 2 * p0[1] + 2 * (1 - t) * t * pc[1] + t ** 2 * p1[1]
        dx = 2 * (1 - t) * (pc[0] - p0[0]) + 2 * t * (p1[0] - pc[0])
        dy = 2 * (1 - t) * (pc[1] - p0[1]) + 2 * t * (p1[1] - pc[1])
        ang = math.degrees(math.atan2(dx, -dy))          # toes point along travel
        side = 20 if i % 2 == 0 else -20                 # alternating steps
        nx, ny = -dy, dx
        n = math.hypot(nx, ny)
        pawprint(x + side * nx / n, y + side * ny / n * 0.35, 47, -ang,
                 alpha=245 - i * 5)

    # ---------------------------------------------------------------- cat
    CX = 1060
    # tail curling around the right side, tip resting in front
    tail_pts = [(CX + 200, 990), (CX + 272, 1046), (CX + 130, 1084),
                (CX - 60, 1088), (CX - 196, 1062)]
    line(tail_pts, NAVY, 38)
    ell(CX - 202, 1060, 24, 21, NAVY)                             # tail tip
    # haunches + body (pear)
    ell(CX - 168, 950, 112, 100, NAVY)
    ell(CX + 168, 950, 112, 100, NAVY)
    d.ellipse(box(CX - 208, 470, CX + 208, 1045), fill=NAVY)
    # straight front leg (viewer right) with neat paw
    rrect(CX + 44, 700, CX + 106, 1012, 30, (38, 52, 82))
    ell(CX + 75, 1018, 48, 29, (38, 52, 82))
    line([(CX + 58, 1002), (CX + 58, 1028)], NAVY_D, 5)           # toe lines
    line([(CX + 92, 1002), (CX + 92, 1028)], NAVY_D, 5)
    # raised front leg (viewer left), paw up in a polite wave
    line([(CX - 118, 735), (CX - 238, 712)], NAVY, 68)
    ell(CX - 118, 735, 38, 38, NAVY)
    # ears
    for sgn in (-1, 1):
        d.polygon([(CX + sgn * 150) * S, 268 * S,
                   (CX + sgn * 196) * S, 108 * S,
                   (CX + sgn * 52) * S, 196 * S], fill=NAVY)
        d.polygon([(CX + sgn * 138) * S, 238 * S,
                   (CX + sgn * 168) * S, 152 * S,
                   (CX + sgn * 82) * S, 200 * S], fill=(214, 164, 150))
    # head
    ell(CX, 372, 198, 182, NAVY)
    # half-lidded eyes: cream almond, lid covering the top, calm pupil
    for sgn in (-1, 1):
        ex = CX + sgn * 82
        ell(ex, 368, 56, 40, CREAM_D)
        d.pieslice(box(ex - 58, 326, ex + 58, 412), start=180, end=360, fill=NAVY)
        d.rectangle(box(ex - 58, 326, ex + 58, 356), fill=NAVY)
        ell(ex, 382, 13, 17, NAVY_D)                              # pupil
        line([(ex - 56, 362), (ex + 56, 362)], NAVY_D, 7)         # lid line
    # nose + flat little mouth
    d.polygon([(CX - 17) * S, 432 * S, (CX + 17) * S, 432 * S,
               CX * S, 452 * S], fill=NOSE)
    line([(CX, 452), (CX, 466)], NAVY_D, 5)
    d.arc(box(CX - 34, 448, CX, 482), start=20, end=150, fill=NAVY_D, width=5 * S)
    d.arc(box(CX, 448, CX + 34, 482), start=30, end=160, fill=NAVY_D, width=5 * S)
    # whiskers
    for sgn in (-1, 1):
        for dy, tilt in [(-14, -16), (2, 0), (18, 16)]:
            line([(CX + sgn * 95, 438 + dy), (CX + sgn * 235, 438 + dy + tilt)],
                 (247, 240, 223, 150), 4)
    # THE paw: raised, pad to the viewer, dripping red
    PX, PY = CX - 272, 700
    ell(PX, PY, 62, 68, NAVY)
    ell(PX, PY + 16, 36, 30, RED)                                 # main pad
    for dx, dy in [(-42, -34), (-15, -50), (15, -50), (42, -34)]:
        ell(PX + dx, PY + dy, 15, 19, RED)                        # toe beans
    ell(PX - 6, PY + 86, 8, 13, RED)                              # one slow drip

    # ---------------------------------------------------------------- finish
    img = img.resize((W, H), Image.LANCZOS)
    # whisper of paper grain so flat areas feel printed, not rendered
    rng = random.Random(7)
    noise = Image.frombytes("L", (W, H), bytes(128 + rng.randint(-22, 22) for _ in range(W * H)))
    img = Image.blend(img, Image.merge("RGB", (noise, noise, noise)), 0.025)
    img = img.quantize(colors=256, method=Image.MEDIANCUT)

    img.save(output_path, format="PNG")
    return output_path


if __name__ == "__main__":
    if len(sys.argv) > 1:
        target = sys.argv[1]
    elif os.environ.get("MAKEFUN_OUTPUT_DIR"):
        target = os.path.join(os.environ["MAKEFUN_OUTPUT_DIR"], "cat-is-innocent.png")
    else:
        target = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                              "cat-is-innocent.png")
    parent = os.path.dirname(os.path.abspath(target))
    os.makedirs(parent, exist_ok=True)
    render(target)
    print("saved", target)
