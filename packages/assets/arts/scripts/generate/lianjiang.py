"""Bespoke landmark portraits for lianjiang — registered into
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


def draw_lianjiang_museum(c, x, base):
    """Lianjiang Museum: the county museum of Luozhou history — modern sand-colored
    block dominated by the great circular bronze-drum motif of local antiquity."""
    sand = rgb(202, 176, 132)
    dark = rgb(140, 116, 82)
    bronze = rgb(116, 96, 58)
    glass = rgb(70, 124, 156)
    c.fill_rect(x - 9, base - 8, x + 9, base, sand)
    c.fill_rect(x - 9, base - 2, x + 9, base, dark)
    c.fill_circle(x - 3, base - 6, 3, bronze)
    c.fill_circle(x - 3, base - 6, 1, sand)
    c.fill_circle(x - 3, base - 6, 0, rgb(228, 175, 55))
    for wx in range(x + 2, x + 8, 3):
        c.fill_rect(wx, base - 6, wx + 1, base - 3, glass)
    c.fill_rect(x - 1, base - 2, x + 1, base, rgb(31, 42, 55))


def draw_lianjiang_stadium(c, x, base):
    """Lianjiang Stadium: the compact county gymnasium bowl — orange curved roof
    shell over a small concrete ring, open to the surrounding hills."""
    concrete = rgb(178, 174, 164)
    dark = rgb(112, 108, 98)
    orange = rgb(196, 106, 48)
    seat = rgb(74, 124, 154)
    c.fill_ellipse(x, base - 4, 12, 4, concrete)
    c.fill_ellipse(x, base - 4, 9, 2, seat)
    c.fill_ellipse(x, base - 4, 6, 1, rgb(62, 132, 83))
    for dx in range(-9, 10):
        lift = 2 - abs(dx) // 4
        c.line(x + dx, base - 7 - lift, x + dx, base - 6 - lift, orange)
    c.line(x - 9, base - 7, x + 9, base - 7, dark)
    for px in (x - 12, x + 12):
        c.line(px, base, px, base - 9, dark)
        c.set(px, base - 10, rgb(232, 230, 210))


def draw_lianjiang_confucius_temple(c, x, base):
    """Lianjiang Confucius Temple: Lingnan academy form — grey brick and red
    timber beneath green glazed tiles with a gently curved ceramic ridge."""
    brick = rgb(146, 116, 92)
    red = rgb(152, 62, 46)
    green = rgb(66, 124, 82)
    dark = rgb(46, 88, 58)
    stone = rgb(184, 176, 158)
    ink = rgb(31, 42, 55)
    c.fill_rect(x - 8, base - 1, x + 8, base, stone)
    c.fill_rect(x - 7, base - 6, x + 7, base - 1, brick)
    for px in range(x - 5, x + 6, 3):
        c.line(px, base - 5, px, base - 1, red)
    c.fill_rect(x - 1, base - 4, x + 1, base - 1, ink)
    c.fill_poly([(x - 9, base - 6), (x, base - 10), (x + 9, base - 6), (x + 7, base - 5), (x - 7, base - 5)], green)
    c.line(x - 7, base - 7, x + 7, base - 7, dark)
    c.set(x - 9, base - 7, green)
    c.set(x + 9, base - 7, green)
    c.fill_rect(x - 2, base - 11, x + 2, base - 10, dark)


def draw_lianjiang_mosque(c, x, base):
    """Lianjiang Mosque: a small coastal Guangdong prayer hall — whitewashed
    walls, horseshoe arches, sea-green dome and one short square minaret."""
    white = rgb(234, 230, 216)
    dark = rgb(178, 172, 154)
    teal = rgb(54, 132, 112)
    deep = rgb(38, 96, 82)
    gold = rgb(228, 175, 55)
    ink = rgb(31, 42, 55)
    c.fill_rect(x - 8, base - 5, x + 7, base, white)
    c.line(x - 8, base - 5, x + 7, base - 5, dark)
    for ax in range(x - 6, x + 5, 4):
        c.fill_rect(ax, base - 3, ax + 1, base - 1, ink)
        c.set(ax, base - 4, ink)
    c.fill_ellipse(x, base - 7, 4, 3, teal)
    c.fill_rect(x - 2, base - 6, x + 2, base - 5, white)
    c.line(x, base - 10, x, base - 12, gold)
    c.fill_rect(x + 8, base - 11, x + 10, base, white)
    c.fill_rect(x + 7, base - 8, x + 11, base - 7, deep)
    c.fill_poly([(x + 7, base - 11), (x + 9, base - 14), (x + 11, base - 11)], teal)
    c.set(x + 9, base - 15, gold)


def draw_lianjiang_church(c, x, base):
    """Lianjiang Church: arcade-town church — cream plaster front, red tile roof,
    round-headed windows and a small side belfry in the qilou streetscape."""
    cream = rgb(226, 214, 188)
    dark = rgb(164, 146, 120)
    tile = rgb(156, 78, 52)
    glass = rgb(72, 126, 160)
    gold = rgb(228, 175, 55)
    c.fill_rect(x - 7, base - 6, x + 6, base, cream)
    for px in range(x - 6, x + 6, 4):
        c.line(px, base - 3, px, base, dark)
    c.fill_poly([(x - 8, base - 6), (x, base - 9), (x + 7, base - 6)], tile)
    for wx in (x - 4, x + 1):
        c.fill_rect(wx, base - 4, wx + 1, base - 2, glass)
        c.set(wx, base - 5, glass)
    c.fill_rect(x + 6, base - 11, x + 8, base, cream)
    c.fill_rect(x + 6, base - 9, x + 8, base - 8, dark)
    c.fill_poly([(x + 5, base - 11), (x + 7, base - 14), (x + 9, base - 11)], tile)
    c.line(x + 7, base - 14, x + 7, base - 16, gold)
    c.line(x + 6, base - 15, x + 8, base - 15, gold)
    c.fill_rect(x - 1, base - 2, x + 1, base, dark)

BESPOKE = {
    "lianjiang": [
        ("lianjiang-museum", draw_lianjiang_museum, 20),
        ("lianjiang-stadium", draw_lianjiang_stadium, 56),
        ("lianjiang-confucius-temple", draw_lianjiang_confucius_temple, 94),
        ("lianjiang-mosque", draw_lianjiang_mosque, 130),
        ("lianjiang-church", draw_lianjiang_church, 162),
    ]
}
