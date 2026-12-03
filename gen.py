#!/usr/bin/env python3
"""Programmatic front-page image for news-image-20261203.

Draws one 1024x1024 PNG with PIL: giant date masthead, six story panels
(vector-style icons + short headlines + key numbers), a ticker strip.
Deterministic: fixed seed, no network, no clock.
"""
import math
import random

from PIL import Image, ImageDraw, ImageFont

W = H = 1024
PAPER = (247, 242, 231)
INK = (17, 20, 28)
RED = (196, 30, 42)
NAVY = (13, 27, 62)
TEAL = (0, 110, 110)
GOLD = (176, 116, 10)
GREEN = (28, 112, 62)
PURPLE = (86, 44, 128)
SLATE = (52, 64, 84)

F_BLACK = "/usr/share/fonts/truetype/noto/NotoSans-Black.ttf"
F_BOLD = "/usr/share/fonts/truetype/noto/NotoSans-Bold.ttf"
F_REG = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def text_w(draw, s, f):
    box = draw.textbbox((0, 0), s, font=f)
    return box[2] - box[0]


def center(draw, cx, y, s, f, fill):
    draw.text((cx - text_w(draw, s, f) / 2, y), s, font=f, fill=fill)


def fit(draw, s, path, max_w, start):
    size = start
    while size > 10 and text_w(draw, s, font(path, size)) > max_w:
        size -= 2
    return font(path, size)


# ---------------------------------------------------------------- icons
def icon_drone(d, x, y, s):
    """Quadcopter drone over a damaged building."""
    cx, cy = x + s // 2, y + s // 3
    arm = s // 3
    for dx, dy in ((-arm, -arm // 2), (arm, -arm // 2), (-arm, arm // 2), (arm, arm // 2)):
        d.line([cx, cy, cx + dx, cy + dy], fill=INK, width=7)
        d.ellipse([cx + dx - 16, cy + dy - 6, cx + dx + 16, cy + dy + 6], outline=INK, width=5)
    d.ellipse([cx - 20, cy - 14, cx + 20, cy + 14], fill=RED)
    d.ellipse([cx - 6, cy - 6, cx + 6, cy + 6], fill=PAPER)
    bx, by = x + s // 5, y + s * 3 // 5
    d.rectangle([bx, by, bx + s * 3 // 5, y + s - 6], fill=SLATE)
    for r in range(3):
        for c in range(4):
            wx, wy = bx + 12 + c * (s // 7), by + 10 + r * (s // 8)
            d.rectangle([wx, wy, wx + s // 11, wy + s // 13], fill=(250, 205, 80))
    d.polygon([(bx + s // 5, by), (bx + s // 3, by - s // 6), (bx + s // 2, by)], fill=RED)


def icon_train(d, x, y, s):
    """Armored green train, side view."""
    ty = y + s // 3
    d.rectangle([x + 6, ty, x + s - 6, ty + s // 3], fill=(34, 96, 58))
    d.rectangle([x + 6, ty, x + s - 6, ty + 12], fill=(20, 60, 36))
    for i in range(5):
        wx = x + 18 + i * (s // 5)
        d.rectangle([wx, ty + 22, wx + s // 8, ty + s // 3 - 14], fill=(190, 220, 235))
    d.rectangle([x + 6, ty + s // 3, x + s - 6, ty + s // 3 + 8], fill=INK)
    for i in range(4):
        wx = x + s // 6 + i * (s // 4)
        d.ellipse([wx - 13, ty + s // 3 + 6, wx + 13, ty + s // 3 + 32], fill=INK)
        d.ellipse([wx - 5, ty + s // 3 + 14, wx + 5, ty + s // 3 + 24], fill=PAPER)
    d.line([x + 2, ty + s // 3 + 34, x + s - 2, ty + s // 3 + 34], fill=INK, width=5)
    d.rectangle([x + s // 2 - 4, ty - 26, x + s // 2 + 4, ty], fill=INK)
    d.polygon([(x + s // 2 + 4, ty - 26), (x + s // 2 + 44, ty - 18), (x + s // 2 + 4, ty - 10)], fill=RED)


def icon_parliament(d, x, y, s):
    """Parliament dome with a ballot check."""
    cx = x + s // 2
    base = y + s - 14
    d.rectangle([x + 8, base - s // 4, x + s - 8, base], fill=(150, 96, 40))
    for i in range(6):
        px = x + 20 + i * (s // 6)
        d.rectangle([px, base - s // 4 + 8, px + 10, base - 6], fill=PAPER)
    d.pieslice([cx - s // 3, y + s // 6, cx + s // 3, y + s // 6 + s // 2], 180, 360, fill=(110, 66, 26))
    d.rectangle([cx - 4, y + s // 10, cx + 4, y + s // 6 + 6], fill=(110, 66, 26))
    d.ellipse([cx - 9, y + s // 10 - 16, cx + 9, y + s // 10 + 2], fill=RED)
    d.rectangle([x + 4, base - s // 4 - 10, x + s - 4, base - s // 4], fill=(110, 66, 26))
    chk = [(cx - s // 5, base - s // 3), (cx - s // 16, base - s // 5), (cx + s // 4, base - s * 2 // 5)]
    d.line(chk, fill=GREEN, width=13, joint="curve")


def icon_chart(d, x, y, s):
    """Rising market chart with mourning band."""
    d.rectangle([x + 10, y + 14, x + s - 10, y + s - 16], fill=(24, 34, 58))
    rises = [0, 14, 8, 30, 44, 62, 88]
    pts = []
    for i, r in enumerate(rises):
        px = x + 26 + i * (s - 52) // 6
        py = y + s - 40 - r
        pts.append((px, max(py, y + 28)))
    d.line(pts, fill=(120, 220, 140), width=9, joint="curve")
    for px, py in pts:
        d.ellipse([px - 7, py - 7, px + 7, py + 7], fill=(120, 220, 140))
    d.line([x + 24, y + s - 30, x + s - 24, y + s - 30], fill=(150, 160, 180), width=4)
    d.polygon([(x + s - 34, y + 14), (x + s - 10, y + 14), (x + s - 10, y + 38)], fill=INK)


def icon_galaxy(d, x, y, s):
    """Spiral galaxy of dots on a dark disc."""
    cx, cy = x + s // 2, y + s // 2
    r = s // 2 - 4
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(8, 10, 30))
    rng = random.Random(20261203)
    for arm in range(3):
        for i in range(90):
            t = i / 90.0
            ang = arm * 2.094 + t * 3.6 + rng.uniform(-0.12, 0.12)
            rad = 8 + t * (r - 16) * rng.uniform(0.82, 1.0)
            px, py = cx + rad * math.cos(ang), cy + rad * math.sin(ang) * 0.82
            sz = 3 if t < 0.5 else 2
            col = (255, 240, 200) if i % 5 else (160, 200, 255)
            d.ellipse([px - sz, py - sz, px + sz, py + sz], fill=col)
    d.ellipse([cx - 12, cy - 12, cx + 12, cy + 12], fill=(255, 244, 210))


def icon_boat(d, x, y, s):
    """Capsizing boat on waves."""
    wy = y + s * 2 // 3
    hull = [(x + 8, wy - 20), (x + s - 14, wy - 44), (x + s - 34, wy + 2), (x + 30, wy + 8)]
    d.polygon(hull, fill=(140, 60, 30))
    d.line([x + s // 3, wy - 26, x + s // 3 + 6, wy - s // 3], fill=INK, width=6)
    d.polygon([(x + s // 3 + 8, wy - s // 3), (x + s // 3 + 8, wy - 30), (x + s // 2 + 16, wy - 34)], fill=(230, 225, 210))
    for row in range(2):
        yy = wy + 16 + row * 20
        for i in range(4):
            xx = x + 6 + i * (s // 4)
            d.arc([xx, yy - 10, xx + s // 4 - 8, yy + 12], 180, 360, fill=(30, 100, 170), width=6)


PANELS = [
    dict(tag="EUROPE · WAR", color=RED, icon=icon_drone, num="24 DEAD",
         head=["RUSSIAN DRONES HIT", "GERMAN EMBASSY"],
         sub="24 killed across Ukraine;\n8 of them in Kyiv, the capital"),
    dict(tag="ASIA · DIPLOMACY", color=GREEN, icon=icon_train, num="44 YEARS",
         head=["KIM IN BEIJING:", "FIRST STATE VISIT"],
         sub="N. Korea's first since 1982;\nXi pledges ties; Kim heads home"),
    dict(tag="SOUTH ASIA · POLITICS", color=GOLD, icon=icon_parliament, num="850 SEATS",
         head=["INDIA VOTES ON", "33% FOR WOMEN"],
         sub="Delimitation vote today: upper\nhouse decides; lower said 363–166"),
    dict(tag="AMERICAS · FINANCE", color=NAVY, icon=icon_chart, num="AGE 96",
         head=["WORLD MOURNS", "WARREN BUFFETT"],
         sub="Tributes pour in for the\n'Oracle of Omaha'"),
    dict(tag="SPACE · SCIENCE", color=PURPLE, icon=icon_galaxy, num="2.8 BILLION",
         head=["GAIA MAPS", "THE MILKY WAY"],
         sub="1.5 trillion observations;\nhidden black holes, new planets"),
    dict(tag="AFRICA · MIGRATION", color=TEAL, icon=icon_boat, num="100+ LOST",
         head=["BOAT CAPSIZES", "OFF MAURITANIA"],
         sub="Migrants feared dead on\nthe Atlantic route to Europe"),
]


def draw_panel(d, p, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(255, 255, 255), outline=INK, width=3)
    d.rectangle([x, y, x + w, y + 42], fill=p["color"])
    d.text((x + 14, y + 9), p["tag"], font=font(F_BOLD, 21), fill=(255, 255, 255))
    nf = fit(d, p["num"], F_BLACK, 200, 30)
    d.text((x + w - text_w(d, p["num"], nf) - 12, y + 5), p["num"], font=nf, fill=(255, 255, 255))
    p["icon"](d, x + w - 152, y + 52, 134)
    hy = y + 54
    for line in p["head"]:
        hf = fit(d, line, F_BLACK, w - 176, 36)
        d.text((x + 14, hy), line, font=hf, fill=INK)
        hy += 41
    sy = hy + 5
    for line in p["sub"].split("\n"):
        sf = fit(d, line, F_REG, w - 176, 20)
        d.text((x + 14, sy), line, font=sf, fill=SLATE)
        sy += 25


def main(out="entry.png"):
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # masthead
    d.rectangle([0, 0, W, 10], fill=RED)
    center(d, W // 2, 22, "THURSDAY · THE WORLD IN ONE DAY", font(F_BOLD, 30), RED)
    mf = fit(d, "3 DECEMBER 2026", F_BLACK, W - 60, 118)
    center(d, W // 2, 58, "3 DECEMBER 2026", mf, INK)
    d.rectangle([36, 196, W - 36, 202], fill=INK)
    center(d, W // 2, 210, "6 STORIES · 5 REGIONS · ONE DAY'S NEWS", font(F_BOLD, 27), NAVY)
    d.rectangle([36, 248, W - 36, 251], fill=INK)

    # panels: 2 cols x 3 rows
    gx, gy, gw, gh, gap = 36, 262, 464, 192, 20
    for i, p in enumerate(PANELS):
        x = gx + (i % 2) * (gw + gap)
        y = gy + (i // 2) * (gh + gap)
        draw_panel(d, p, x, y, gw, gh)

    # ticker
    ty = gy + 3 * gh + 2 * gap + 18
    d.rectangle([0, ty, W, ty + 104], fill=INK)
    center(d, W // 2, ty + 8, "ALSO TODAY: BRENT $96 AS TANKERS HIT HORMUZ MINES", font(F_BOLD, 25), (255, 255, 255))
    center(d, W // 2, ty + 42, "MICHAEL CAINE DIES AT 93 · 'SLOPAGANDA' IS OXFORD'S WORD OF 2026", font(F_BOLD, 25), (255, 214, 90))
    center(d, W // 2, ty + 76, "Reported 3 December 2026 · Reuters · AP · BBC · ESA · IOM", font(F_REG, 18), (190, 198, 214))
    img.save(out, "PNG", optimize=True)
    print("wrote", out)


if __name__ == "__main__":
    main()
