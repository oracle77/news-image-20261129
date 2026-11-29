#!/usr/bin/env python3
"""Render the 29 November 2026 world-news front page (1024x1024 PNG).

All text is drawn with PIL from verified facts (see NEWS.md in this folder),
so no glyph is ever garbled by an image model. Layout is a newspaper front
page: masthead with the date, one hero story, four panels, one ALSO strip.
Pattern reused from news-image-20261127; only the date, content and hero
icon changed. 29 Nov 2026 is a Sunday: Spain votes in a snap election and
OPEC+ meets the same day, so both anchor the page as events happening
ON 29 Nov, with Taiwan's overnight results, Myanmar and the LA quake
leading the rest of the day's cycle.
"""
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (247, 243, 234)
INK = (20, 32, 46)
NAVY = (18, 38, 63)
RED = (179, 38, 30)
BLUE = (29, 78, 137)
TEAL = (15, 118, 110)
ORANGE = (242, 140, 40)
WHITE = (255, 255, 255)

BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
REG = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "entry.png")


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if draw.textlength(t, font=fnt) <= max_w:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def text_block(draw, x, y, text, fnt, color, max_w, leading):
    lines = wrap(draw, text, fnt, max_w)
    for ln in lines:
        draw.text((x, y), ln, font=fnt, fill=color)
        y += leading
    return y


def kicker(draw, x, y, label, color):
    draw.text((x, y), label, font=font(BOLD, 22), fill=color)
    return y + 30


# ---------- icons (flat, drawn) ----------
def icon_ballot(d, x, y):
    # A ballot box: slotted lid, box body, and a ballot slip going in,
    # with a red tick on the slip.
    d.rectangle([x, y, x + 132, y + 22], fill=(242, 140, 40))
    d.rectangle([x + 46, y + 8, x + 86, y + 14], fill=NAVY)
    d.rectangle([x + 8, y + 22, x + 124, y + 150], fill=(242, 140, 40))
    d.rectangle([x + 8, y + 22, x + 124, y + 44], fill=(217, 116, 22))
    # ballot slip rising out of the slot, tilted slightly
    d.polygon([(x + 52, y - 58), (x + 96, y - 58), (x + 90, y + 10),
               (x + 58, y + 10)], fill=WHITE)
    d.line([(x + 62, y - 40), (x + 70, y - 28), (x + 88, y - 50)],
           fill=RED, width=6)
    d.text((x + 22, y + 162), "38.7m vote", font=font(BOLD, 22),
           fill=(205, 216, 228))


# ---------- page ----------
img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)
M = 28  # margin

# Masthead
d.text((M, 18), "WORLD NEWS", font=font(BOLD, 92), fill=INK)
d.text((M, 118), "SUNDAY  ·  29 NOVEMBER 2026", font=font(BOLD, 36), fill=RED)
d.rectangle([M, 168, W - M, 172], fill=INK)
d.rectangle([M, 176, W - M, 178], fill=INK)

# Hero panel: Spain votes in snap election
hy0, hy1 = 192, 474
d.rounded_rectangle([M, hy0, W - M, hy1], radius=10, fill=NAVY)
d.text((M + 24, hy0 + 20), "EUROPE  ·  MADRID", font=font(BOLD, 23), fill=(242, 140, 40))
y = text_block(d, M + 24, hy0 + 56, "SPAIN VOTES IN SNAP ELECTION",
               font(BOLD, 40), WHITE, 660, 48)
d.text((M + 24, y + 10), "38.7m voters decide today; PP leads polls,",
       font=font(REG, 25), fill=(205, 216, 228))
d.text((M + 24, y + 44), "Vox may enter cabinet for first time.",
       font=font(REG, 25), fill=(205, 216, 228))
icon_ballot(d, 800, hy0 + 96)


def panel(x0, y0, x1, y1, kicker_text, kicker_color, headline, deck):
    d.rounded_rectangle([x0, y0, x1, y1], radius=8, fill=WHITE,
                        outline=(200, 192, 178), width=2)
    d.rectangle([x0 + 8, y0, x1 - 8, y0 + 6], fill=kicker_color)
    tx = x0 + 20
    kicker(d, tx, y0 + 18, kicker_text, kicker_color)
    y = text_block(d, tx, y0 + 52, headline, font(BOLD, 31), INK, (x1 - x0) - 40, 38)
    text_block(d, tx, y + 6, deck, font(REG, 21), (60, 70, 84), (x1 - x0) - 40, 28)


# Row 2
panel(M, 488, 502, 692, "ASIA  ·  TAIPEI", RED,
      "TAIWAN: KMT 11, DPP 10",
      "Nuclear referendum passes, 62% yes, 7.43m votes.")
panel(522, 488, W - M, 692, "ENERGY  ·  OPEC+", BLUE,
      "OPEC+ MEETS TODAY ON 2027 OUTPUT",
      "Q1 targets set to hold; capacity row clouds quotas.")

# Row 3
panel(M, 706, 502, 910, "ASIA  ·  MYANMAR", TEAL,
      "WEDDING AIRSTRIKE KILLS 21",
      "Three-day bombing toll hits 60, after genocide ruling.")
panel(522, 706, W - M, 910, "USA  ·  LOS ANGELES", ORANGE,
      "M5.0 QUAKE RATTLES LOS ANGELES",
      "Biggest since 2014; LAX windows shatter, aftershocks follow.")

# Bottom strip
d.rectangle([M, 924, W - M, 984], fill=INK)
d.text((M + 20, 940), "ALSO:", font=font(BOLD, 26), fill=(242, 140, 40))
d.text((M + 118, 940), "Karachi toll rises to 11 \u00b7 Davis Cup: Spain reach final",
       font=font(BOLD, 26), fill=WHITE)

img.save(OUT, optimize=True)
print("saved", img.size)
print("bytes:", os.path.getsize(OUT))
