"""Bespoke landmark portraits for nanhai — registered into
BESPOKE_LANDMARKS by the loader at the end of generate_capitals.py.
"""

from _ealib import (
    rgb,    GREY_TILE,
    IMPERIAL_YELLOW,
    RED_WALL,
    STONE,
    TEMPLE_GREEN,
    museum_box,
    pagoda,
    stadium_bowl,
    temple_hall,
)


def draw_xiqiao_mountain_temple(c, x, base):
    """Xiqiao Mountain Temple: red and gold halls terraced into Nanhai's green
    volcanic mountain slopes."""
    green = rgb(62, 110, 62)
    red = rgb(158, 58, 44)
    gold = rgb(204, 154, 62)
    tile = rgb(72, 72, 68)
    c.fill_poly([(x - 15, base), (x - 7, base - 11), (x + 1, base - 6), (x + 8, base - 14), (x + 15, base)], green)
    for hx, hy, w in [(x - 6, base - 4, 7), (x + 4, base - 8, 6)]:
        c.fill_rect(hx - w // 2, hy - 3, hx + w // 2, hy, red)
        c.fill_poly([(hx - w // 2 - 2, hy - 3), (hx, hy - 6), (hx + w // 2 + 2, hy - 3)], gold if hx < x else tile)

def draw_nanhai_guanyin_temple(c, x, base):
    """Nanhai Guanyin: colossal white seated Guanyin on Xiqiao Mountain, robed
    vertical figure towering over tiny temple roofs."""
    white = rgb(238, 236, 226)
    shade = rgb(196, 190, 176)
    gold = rgb(216, 178, 74)
    green = rgb(62, 110, 62)
    red = rgb(158, 58, 44)
    c.fill_poly([(x - 14, base), (x - 6, base - 6), (x + 6, base - 7), (x + 14, base)], green)
    # tiny temple at foot
    c.fill_rect(x - 10, base - 3, x - 5, base, red)
    c.fill_poly([(x - 11, base - 3), (x - 8, base - 5), (x - 4, base - 3)], gold)
    # giant robed figure and halo/crown
    c.fill_poly([(x - 3, base), (x - 2, base - 15), (x + 2, base - 15), (x + 4, base)], white)
    c.fill_circle(x, base - 16, 3, white)
    c.set(x, base - 19, gold)
    c.line(x - 3, base - 9, x + 3, base - 9, shade)
    c.line(x, base - 14, x, base - 3, shade)

def draw_nanhai_museum(c, x, base):
    """Nanhai Museum: broad contemporary museum mass with rounded ceramic-like
    central volume, referencing the region's craft and trade heritage."""
    stone = rgb(188, 176, 150)
    terracotta = rgb(178, 100, 58)
    glass = rgb(82, 126, 148)
    ink = rgb(32, 28, 26)
    c.fill_rect(x - 13, base - 6, x + 13, base, stone)
    c.fill_rect(x - 11, base - 5, x - 4, base - 2, glass)
    c.fill_rect(x + 4, base - 5, x + 11, base - 2, glass)
    c.fill_circle(x, base - 7, 6, terracotta)
    c.fill_rect(x - 6, base - 7, x + 6, base - 4, terracotta)
    c.fill_rect(x - 2, base - 4, x + 2, base, ink)

def draw_nanhai_sports_center_stadium(c, x, base):
    """Nanhai Sports Center Stadium: blue-silver oval with repeating fin-like
    roof blades suited to the Pearl River delta cityscape."""
    blue = rgb(76, 130, 172)
    silver = rgb(190, 194, 188)
    green = rgb(58, 132, 72)
    white = rgb(232, 234, 226)
    c.fill_ellipse(x, base - 5, 14, 6, silver)
    c.fill_ellipse(x, base - 5, 11, 4, blue)
    c.fill_ellipse(x, base - 5, 7, 2, green)
    c.fill_rect(x - 7, base - 5, x + 7, base - 3, green)
    for px in range(x - 11, x + 12, 4):
        c.fill_poly([(px, base - 8), (px + 1, base - 14), (px + 3, base - 8)], white)

def draw_kangshan_pagoda(c, x, base):
    """Kangshan Pagoda: slender old brick pagoda rising above a green knoll,
    its many narrow eaves tapering sharply."""
    brick = rgb(150, 82, 52)
    tile = rgb(78, 72, 66)
    green = rgb(62, 110, 62)
    gold = rgb(216, 178, 74)
    c.fill_poly([(x - 12, base), (x, base - 7), (x + 12, base)], green)
    y = base - 3
    w = 8
    for tier in range(7):
        c.fill_rect(x - w // 2, y - 2, x + w // 2, y, brick)
        c.fill_poly([(x - w // 2 - 2, y - 2), (x, y - 4), (x + w // 2 + 2, y - 2)], tile)
        y -= 4
        w = max(2, w - 1)
    c.line(x, y + 1, x, y - 2, gold)

BESPOKE = {
    "nanhai": [
        ("xiqiao-mountain-temple", draw_xiqiao_mountain_temple, 20),
        ("nanhai-guanyin-temple", draw_nanhai_guanyin_temple, 56),
        ("nanhai-museum", draw_nanhai_museum, 94),
        ("nanhai-sports-center-stadium", draw_nanhai_sports_center_stadium, 130),
        ("kangshan-pagoda", draw_kangshan_pagoda, 162),
    ]
}
