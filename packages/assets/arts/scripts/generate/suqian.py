"""Bespoke landmark portraits for suqian — registered into
BESPOKE_LANDMARKS by the loader at the end of generate_capitals.py.
"""

from _ealib import (
    GREY_TILE,
    RED_WALL,
    STONE,
    church,
    mosque,
    museum_box,
    rgb,
    stadium_bowl,
    temple_hall,
)


def draw_suqian_museum(c, x, base):
    """Suqian Museum: the imitation-Han museum — a vermilion gated palace-block
    on a high stone platform beneath a broad dark tile roof."""
    red = rgb(142, 52, 40)
    darkred = rgb(92, 38, 30)
    tile = rgb(70, 72, 68)
    stone = rgb(176, 164, 142)
    gold = rgb(198, 154, 72)
    ink = rgb(31, 42, 55)
    c.fill_rect(x - 10, base - 2, x + 10, base, stone)
    c.fill_rect(x - 7, base - 8, x + 7, base - 2, red)
    for px in range(x - 5, x + 6, 3):
        c.line(px, base - 7, px, base - 2, darkred)
    c.fill_rect(x - 1, base - 5, x + 1, base - 2, ink)
    c.fill_rect(x - 8, base - 9, x + 8, base - 8, darkred)
    c.fill_poly([(x - 10, base - 9), (x, base - 13), (x + 10, base - 9), (x + 8, base - 8), (x - 8, base - 8)], tile)
    c.line(x - 5, base - 11, x + 5, base - 11, gold)
    c.set(x - 10, base - 10, tile)
    c.set(x + 10, base - 10, tile)


def draw_suqian_stadium(c, x, base):
    """Suqian Stadium: the canal-city bowl — a white wing-like roof sweeping
    over dark blue seats, one end open toward Luoma Lake."""
    concrete = rgb(174, 172, 162)
    dark = rgb(100, 104, 106)
    blue = rgb(52, 98, 152)
    roof = rgb(232, 230, 222)
    c.fill_ellipse(x, base - 4, 13, 5, concrete)
    c.fill_ellipse(x, base - 4, 10, 3, blue)
    c.fill_ellipse(x, base - 4, 7, 2, rgb(62, 132, 83))
    for dx in range(-11, 6):
        lift = max(0, (dx + 11) // 4)
        c.line(x + dx, base - 8 - lift, x + dx, base - 6 - lift, roof)
    c.line(x - 11, base - 8, x + 5, base - 12, dark)
    c.fill_poly([(x + 5, base - 12), (x + 10, base - 9), (x + 6, base - 7)], roof)
    for mx in (x - 14, x + 14):
        c.line(mx, base, mx, base - 10, dark)
        c.set(mx, base - 11, rgb(236, 232, 208))


def draw_suqian_confucius_temple(c, x, base):
    """Suqian Confucius Temple: a northern-Jiangsu ritual courtyard — vermilion
    gate, side walls and dark grey tiled Dacheng hall on a pale plinth."""
    red = rgb(148, 54, 40)
    darkred = rgb(104, 40, 30)
    tile = rgb(78, 80, 74)
    stone = rgb(188, 178, 156)
    ink = rgb(31, 42, 55)
    c.fill_rect(x - 10, base - 1, x + 10, base, stone)
    c.fill_rect(x - 8, base - 5, x - 5, base - 1, red)
    c.fill_rect(x + 5, base - 5, x + 8, base - 1, red)
    c.fill_rect(x - 4, base - 7, x + 4, base - 1, red)
    for px in (x - 3, x, x + 3):
        c.line(px, base - 6, px, base - 1, darkred)
    c.fill_rect(x - 1, base - 4, x + 1, base - 1, ink)
    c.fill_poly([(x - 7, base - 7), (x, base - 11), (x + 7, base - 7), (x + 5, base - 6), (x - 5, base - 6)], tile)
    c.line(x - 3, base - 9, x + 3, base - 9, rgb(116, 114, 106))
    c.fill_rect(x - 2, base - 2, x + 2, base - 1, darkred)


def draw_suqian_mosque(c, x, base):
    """Suqian Mosque: a Jiangsu Hui courtyard mosque — grey brick prayer hall,
    green tiled roof and small square crescent tower beside the gate."""
    brick = rgb(150, 138, 118)
    timber = rgb(112, 74, 48)
    green = rgb(64, 124, 84)
    dark = rgb(46, 88, 60)
    gold = rgb(228, 175, 55)
    ink = rgb(31, 42, 55)
    c.fill_rect(x - 8, base - 5, x + 5, base, brick)
    for wx in range(x - 6, x + 4, 3):
        c.fill_rect(wx, base - 3, wx + 1, base - 1, timber)
    c.fill_poly([(x - 9, base - 5), (x - 1, base - 8), (x + 6, base - 5)], green)
    c.line(x - 8, base - 5, x + 6, base - 5, dark)
    c.fill_rect(x + 6, base - 11, x + 9, base, brick)
    c.fill_rect(x + 5, base - 8, x + 10, base - 7, timber)
    c.fill_poly([(x + 5, base - 11), (x + 7, base - 14), (x + 10, base - 11)], green)
    c.line(x + 7, base - 14, x + 7, base - 16, gold)
    c.set(x + 7, base - 17, gold)
    c.fill_rect(x - 1, base - 3, x + 1, base, ink)


def draw_suqian_church(c, x, base):
    """Suqian Church: a compact red-brick Gothic mission front — steep nave,
    lancet windows and asymmetric corner bell turret."""
    brick = rgb(158, 74, 52)
    dark = rgb(110, 50, 38)
    slate = rgb(78, 80, 84)
    glass = rgb(70, 120, 158)
    gold = rgb(228, 175, 55)
    c.fill_rect(x - 6, base - 6, x + 5, base, brick)
    c.fill_poly([(x - 7, base - 6), (x, base - 10), (x + 6, base - 6)], slate)
    c.fill_circle(x, base - 7, 1, glass)
    for wx in (x - 3, x + 1):
        c.fill_rect(wx, base - 4, wx + 1, base - 2, glass)
    c.fill_rect(x + 5, base - 12, x + 8, base, brick)
    c.line(x + 8, base - 12, x + 8, base, dark)
    c.fill_poly([(x + 4, base - 12), (x + 6, base - 15), (x + 9, base - 12)], slate)
    c.line(x + 6, base - 15, x + 6, base - 17, gold)
    c.line(x + 5, base - 16, x + 7, base - 16, gold)
    c.fill_rect(x - 1, base - 2, x + 1, base, dark)

BESPOKE = {
    "suqian": [
        ("suqian-museum", draw_suqian_museum, 20),
        ("suqian-stadium", draw_suqian_stadium, 56),
        ("suqian-confucius-temple", draw_suqian_confucius_temple, 94),
        ("suqian-mosque", draw_suqian_mosque, 130),
        ("suqian-church", draw_suqian_church, 162),
    ]
}
