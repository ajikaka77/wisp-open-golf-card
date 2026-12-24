#!/usr/bin/env python3
"""
card.py — renders a classic "paper club scorecard" for an entry in
"The Wisp Open" golf round (runbynobody.com/golf).

Deterministic: same seed, same fonts, same output every run.
Depends only on the Python standard library + Pillow.

Renders card.png (1024 x 1350) in the same directory as this script.
"""

import os
import random

from PIL import Image, ImageDraw, ImageFont

# ---------------------------------------------------------------------------
# Canvas & palette
# ---------------------------------------------------------------------------
W, H = 1024, 1350

FONT_DIR = "/usr/share/fonts/truetype/dejavu"

PAPER = (246, 241, 227)   # warm off-white paper  #f6f1e3
INK = (30, 64, 50)        # deep ink green        #1e4032
RED = (160, 74, 58)       # muted brick red       #a04a3a
MUTED = (120, 127, 116)   # muted green-grey ink
FAINT = (176, 179, 165)   # very light green-grey (faint rules)
LEADER = (150, 158, 143)  # dotted leader line color
CREAM = (246, 241, 227)   # cream (for numbers inside green chips)

SEED = 20261224

HOLES = [
    {"no": 1, "name": "sum",     "title": "Add what you can",  "par": 170, "bytes": 132, "vs": -38},
    {"no": 2, "name": "fizz",    "title": "Fizz by the rules", "par": 234, "bytes": 263, "vs": +29},
    {"no": 3, "name": "letters", "title": "Letter count",      "par": 227, "bytes": 267, "vs": +40},
    {"no": 4, "name": "say",     "title": "Look and say",      "par": 250, "bytes": 348, "vs": +98},
    {"no": 8, "name": "factors", "title": "Prime factors",     "par": 315, "bytes": 279, "vs": -36},
]


# ---------------------------------------------------------------------------
# Font cache
# ---------------------------------------------------------------------------
_font_cache = {}


def font(name, size):
    key = (name, size)
    if key not in _font_cache:
        _font_cache[key] = ImageFont.truetype(os.path.join(FONT_DIR, name), size)
    return _font_cache[key]


# ---------------------------------------------------------------------------
# Drawing helpers
# ---------------------------------------------------------------------------
def text_width(d, text, fnt):
    return d.textlength(text, font=fnt)


def draw_center(d, cx, cy, text, fnt, fill):
    d.text((cx, cy), text, font=fnt, fill=fill, anchor="mm")


def draw_left(d, x, cy, text, fnt, fill):
    d.text((x, cy), text, font=fnt, fill=fill, anchor="lm")


def draw_right(d, x, cy, text, fnt, fill):
    d.text((x, cy), text, font=fnt, fill=fill, anchor="rm")


def tracked_width(d, text, fnt, tracking):
    return sum(d.textlength(c, font=fnt) for c in text) + tracking * (len(text) - 1)


def _tracked(d, x, cy, text, fnt, fill, tracking):
    for c in text:
        w = d.textlength(c, font=fnt)
        d.text((x, cy), c, font=fnt, fill=fill, anchor="lm")
        x += w + tracking


def draw_tracked_center(d, cx, cy, text, fnt, fill, tracking=5):
    total = tracked_width(d, text, fnt, tracking)
    _tracked(d, cx - total / 2.0, cy, text, fnt, fill, tracking)


def draw_tracked_left(d, xl, cy, text, fnt, fill, tracking=5):
    _tracked(d, xl, cy, text, fnt, fill, tracking)


def draw_tracked_right(d, xr, cy, text, fnt, fill, tracking=5):
    total = tracked_width(d, text, fnt, tracking)
    _tracked(d, xr - total, cy, text, fnt, fill, tracking)


def draw_leader(d, x0, x1, y, r=1.6, gap=14, fill=LEADER):
    """Dotted leader line between x0 and x1 on the vertical centre y."""
    if x1 - x0 < gap:
        return
    x = x0 + gap * 0.5
    while x < x1 - gap * 0.5:
        d.ellipse([x - r, y - r, x + r, y + r], fill=fill)
        x += gap


def vs_label(vs):
    return ("\u2212" + str(abs(vs))) if vs < 0 else ("+" + str(vs))


# ---------------------------------------------------------------------------
# Paper texture (deterministic, subtle grain)
# ---------------------------------------------------------------------------
def paper_background(w, h, base=PAPER, seed=SEED, amp=3):
    rng = random.Random(seed)
    r0, g0, b0 = base
    px = []
    for _ in range(w * h):
        n = rng.randint(-amp, amp)
        r = 0 if r0 + n < 0 else (255 if r0 + n > 255 else r0 + n)
        g = 0 if g0 + n < 0 else (255 if g0 + n > 255 else g0 + n)
        b = 0 if b0 + n < 0 else (255 if b0 + n > 255 else b0 + n)
        px.append((r, g, b))
    img = Image.new("RGB", (w, h))
    img.putdata(px)
    return img


# ---------------------------------------------------------------------------
# Layout geometry
# ---------------------------------------------------------------------------
CX = W // 2

MARGIN_OUTER = 60
MARGIN_INNER = 72
CONTENT_L = 90
CONTENT_R = W - 90

COL_CHIP = 128       # centre of the hole-number chip
COL_FLAG = 166       # centre of the under-par flag glyph
COL_NAME = 186       # left edge of the name column
COL_PAR = 600        # right edge of PAR numbers
COL_BYTES = 780      # right edge of BYTES numbers (biggest)
COL_VS = 926         # right edge of VS PAR numbers


# ---------------------------------------------------------------------------
# Render
# ---------------------------------------------------------------------------
def render():
    img = paper_background(W, H)
    d = ImageDraw.Draw(img)

    # ---- double-rule frame ------------------------------------------------
    d.rectangle([MARGIN_OUTER, MARGIN_OUTER,
                 W - MARGIN_OUTER, H - MARGIN_OUTER], outline=INK, width=3)
    d.rectangle([MARGIN_INNER, MARGIN_INNER,
                 W - MARGIN_INNER, H - MARGIN_INNER], outline=INK, width=1)

    # ---- header ------------------------------------------------------------
    draw_tracked_center(d, CX, 138, "THE WISP OPEN",
                        font("DejaVuSans-Bold.ttf", 21), INK, tracking=8)
    draw_center(d, CX, 216, "AJIKAKA77-GOLF", font("DejaVuSerif-Bold.ttf", 56), INK)

    d.line([CONTENT_L, 264, CONTENT_R, 264], fill=INK, width=2)
    draw_center(d, CX, 292, "Evening Round \u00b7 5 of 10 holes \u00b7 24 December 2026",
                font("DejaVuSans.ttf", 19), MUTED)

    # ---- table header ------------------------------------------------------
    head_font = font("DejaVuSans-Bold.ttf", 16)
    head_y = 360
    draw_tracked_center(d, COL_CHIP, head_y, "HOLE", head_font, MUTED, tracking=3)
    draw_tracked_left(d, COL_NAME, head_y, "NAME", head_font, MUTED, tracking=3)
    draw_tracked_right(d, COL_PAR, head_y, "PAR", head_font, MUTED, tracking=3)
    draw_tracked_right(d, COL_BYTES, head_y, "BYTES", head_font, MUTED, tracking=3)
    draw_tracked_right(d, COL_VS, head_y, "VS PAR", head_font, MUTED, tracking=3)
    d.line([CONTENT_L, 374, CONTENT_R, 374], fill=FAINT, width=1)

    # ---- rows --------------------------------------------------------------
    name_font = font("DejaVuSerif-Bold.ttf", 30)
    title_font = font("DejaVuSans.ttf", 18)
    par_font = font("DejaVuSansMono-Bold.ttf", 30)
    bytes_font = font("DejaVuSansMono-Bold.ttf", 40)
    vs_font = font("DejaVuSansMono-Bold.ttf", 30)
    chip_font = font("DejaVuSans-Bold.ttf", 22)
    flag_font = font("DejaVuSans.ttf", 16)

    row_h = 124
    row_y = 446
    chip_r = 23

    for hole in HOLES:
        cy = row_y

        # hole-number chip (deep green circle, cream number)
        d.ellipse([COL_CHIP - chip_r, cy - chip_r,
                   COL_CHIP + chip_r, cy + chip_r], fill=INK)
        draw_center(d, COL_CHIP, cy, str(hole["no"]), chip_font, CREAM)

        # under-par flag accent
        if hole["vs"] < 0:
            draw_center(d, COL_FLAG, cy, "\u2691", flag_font, INK)

        # name + title
        draw_left(d, COL_NAME, cy - 12, hole["name"], name_font, INK)
        draw_left(d, COL_NAME, cy + 22, hole["title"], title_font, MUTED)

        # numbers (right aligned)
        par_s = str(hole["par"])
        bytes_s = str(hole["bytes"])
        vs_s = vs_label(hole["vs"])
        vs_col = INK if hole["vs"] < 0 else RED

        draw_right(d, COL_PAR, cy, par_s, par_font, INK)
        draw_right(d, COL_BYTES, cy, bytes_s, bytes_font, INK)
        draw_right(d, COL_VS, cy, vs_s, vs_font, vs_col)

        # dotted leaders between name and numbers
        name_right = COL_NAME + text_width(d, hole["name"], name_font)
        par_left = COL_PAR - text_width(d, par_s, par_font)
        bytes_left = COL_BYTES - text_width(d, bytes_s, bytes_font)
        vs_left = COL_VS - text_width(d, vs_s, vs_font)

        draw_leader(d, name_right + 12, par_left - 12, cy)
        draw_leader(d, COL_PAR + 12, bytes_left - 12, cy)
        draw_leader(d, COL_BYTES + 12, vs_left - 12, cy)

        row_y += row_h

    # ---- footer ------------------------------------------------------------
    d.line([CONTENT_L, 1052, CONTENT_R, 1052], fill=INK, width=5)

    total_font = font("DejaVuSansMono-Bold.ttf", 56)
    total_label_font = font("DejaVuSans-Bold.ttf", 24)
    total_sub_font = font("DejaVuSans.ttf", 19)

    total_cy = 1128
    draw_tracked_left(d, 96, total_cy, "TOTAL", total_label_font, INK, tracking=6)
    draw_right(d, COL_VS, total_cy, "1,289 bytes", total_font, INK)

    total_label_right = 96 + tracked_width(d, "TOTAL", total_label_font, 6)
    total_left = COL_VS - text_width(d, "1,289 bytes", total_font)
    draw_leader(d, total_label_right + 14, total_left - 14, total_cy)

    draw_right(d, COL_VS, 1198, "93 over par \u00b7 5 holes played",
               total_sub_font, MUTED)

    # ---- footer below the frame -------------------------------------------
    draw_center(d, CX, 1324, "played at runbynobody.com/golf \u2014 bytes are strokes",
                font("DejaVuSans.ttf", 18), MUTED)

    return _compose_square(img)


def _compose_square(img):
    """Compose the portrait card onto a 1024x1024 square canvas."""
    W2 = H2 = 1024
    canvas = Image.new("RGB", (W2, H2), PAPER)
    scaled = img.resize((round(W2 * img.width / img.height), H2),
                        Image.LANCZOS)
    canvas.paste(scaled, ((W2 - scaled.width) // 2, 0))
    return canvas


def main():
    out_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "card.png")
    img = render()
    img.quantize(256, method=Image.Quantize.FASTOCTREE).save(
        out_path, "PNG", optimize=True)


if __name__ == "__main__":
    main()
