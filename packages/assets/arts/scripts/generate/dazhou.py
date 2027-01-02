"""Bespoke landmark portraits for dazhou — registered into
BESPOKE_LANDMARKS by the loader at the end of generate_capitals.py.
"""

from _ealib import (
    GREY_TILE,
    RED_WALL,
    STONE,
    TEMPLE_GREEN,
    church,
    mosque,
    museum_box,
    rgb,
    stadium_bowl,
    temple_hall,
)


def draw_dazhou_museum(c, x, base):
    """Dazhou Museum: four storeys of pale granite split by a coated-glass
    central slot, with the sandstone relief band of Ba history across the hall."""
    ink = rgb(31, 42, 55)
    stone = rgb(188, 190, 184)
    dark = rgb(132, 136, 134)
    glass = rgb(78, 138, 170)
    relief = rgb(166, 126, 82)
    c.fill_rect(x - 10, base - 1, x + 10, base, dark)
    c.fill_rect(x - 9, base - 9, x - 2, base - 1, stone)
    c.fill_rect(x + 2, base - 9, x + 9, base - 1, stone)
    c.fill_rect(x - 1, base - 10, x + 1, base - 1, glass)
    c.line(x, base - 10, x, base - 1, rgb(120, 176, 202))
    c.fill_rect(x - 8, base - 4, x + 8, base - 3, relief)
    for wx in range(x - 7, x + 8, 3):
        c.set(wx, base - 6, dark)
        c.set(wx, base - 8, dark)
    c.fill_rect(x - 1, base - 2, x + 1, base, ink)


def draw_dazhou_stadium(c, x, base):
    """Dazhou Stadium: the riverside sports bowl — a low concrete ellipse under
    a rising crescent of steel roof, open at the river end."""
    concrete = rgb(180, 178, 168)
    dark = rgb(108, 112, 112)
    seat = rgb(72, 112, 156)
    roof = rgb(224, 222, 212)
    c.fill_ellipse(x, base - 4, 14, 5, concrete)
    c.fill_ellipse(x, base - 4, 11, 3, dark)
    c.fill_ellipse(x, base - 4, 8, 2, seat)
    c.fill_rect(x - 7, base - 5, x + 7, base - 3, rgb(62, 132, 83))
    for dx in range(-11, 4):
        rise = (dx + 11) // 4
        c.line(x + dx, base - 8 - rise, x + dx, base - 6 - rise, roof)
    c.line(x - 11, base - 8, x + 3, base - 11, dark)
    for mx in (x - 14, x + 13):
        c.line(mx, base, mx, base - 12, dark)
        c.fill_rect(mx - 1, base - 13, mx + 1, base - 12, rgb(232, 230, 210))


def draw_dazhou_confucius_temple(c, x, base):
    """Dazhou Confucius Temple: the red-walled Dacheng hall in its courtyard —
    five bays of columns, side wings, and a broad double-eaved tiled roof."""
    red = rgb(158, 58, 44)
    deep = rgb(108, 40, 32)
    tile = rgb(82, 86, 82)
    stone = rgb(184, 176, 158)
    ink = rgb(31, 42, 55)
    c.fill_rect(x - 10, base - 1, x + 10, base, stone)
    c.fill_rect(x - 9, base - 5, x - 6, base - 1, red)
    c.fill_rect(x + 6, base - 5, x + 9, base - 1, red)
    c.fill_poly([(x - 10, base - 5), (x - 7, base - 7), (x - 5, base - 5)], tile)
    c.fill_poly([(x + 5, base - 5), (x + 7, base - 7), (x + 10, base - 5)], tile)
    c.fill_rect(x - 5, base - 7, x + 5, base - 1, red)
    for px in range(x - 4, x + 5, 2):
        c.line(px, base - 6, px, base - 1, deep)
    c.fill_rect(x - 1, base - 4, x + 1, base - 1, ink)
    c.fill_rect(x - 6, base - 8, x + 6, base - 7, deep)
    c.fill_poly([(x - 7, base - 8), (x, base - 12), (x + 7, base - 8)], tile)
    c.line(x - 5, base - 9, x + 5, base - 9, rgb(122, 126, 118))
    c.set(x - 7, base - 9, tile)
    c.set(x + 7, base - 9, tile)


def draw_dazhou_mosque(c, x, base):
    """Dazhou Mosque: a Sichuan Hui courtyard mosque — Chinese timber prayer
    hall under green tiles, the small moon-watching tower rising behind."""
    wall = rgb(222, 210, 188)
    timber = rgb(130, 82, 52)
    green = rgb(66, 128, 90)
    dark = rgb(48, 88, 64)
    gold = rgb(228, 175, 55)
    c.fill_rect(x - 8, base - 5, x + 6, base, wall)
    for px in range(x - 7, x + 6, 3):
        c.line(px, base - 4, px, base, timber)
    c.fill_poly([(x - 9, base - 5), (x - 1, base - 8), (x + 7, base - 5)], green)
    c.line(x - 8, base - 5, x + 7, base - 5, dark)
    c.fill_rect(x + 5, base - 10, x + 8, base, wall)
    c.fill_poly([(x + 4, base - 10), (x + 6, base - 13), (x + 9, base - 10)], green)
    c.line(x + 6, base - 13, x + 6, base - 15, gold)
    c.set(x + 6, base - 16, gold)
    c.fill_rect(x - 1, base - 3, x + 1, base, timber)


def draw_dazhou_church(c, x, base):
    """Dazhou Church: a red-brick mission church — steep gabled nave, paired
    lancets and a slim corner bell tower capped by a cross."""
    brick = rgb(164, 82, 58)
    dark = rgb(116, 54, 40)
    slate = rgb(82, 86, 92)
    glass = rgb(74, 128, 160)
    gold = rgb(228, 175, 55)
    c.fill_rect(x - 6, base - 7, x + 5, base, brick)
    c.fill_poly([(x - 7, base - 7), (x, base - 11), (x + 6, base - 7)], slate)
    c.fill_circle(x, base - 5, 1, glass)
    for wx in (x - 3, x + 2):
        c.fill_rect(wx, base - 4, wx + 1, base - 2, glass)
        c.set(wx, base - 5, glass)
    c.fill_rect(x + 6, base - 12, x + 8, base, brick)
    c.line(x + 8, base - 12, x + 8, base, dark)
    c.fill_poly([(x + 5, base - 12), (x + 7, base - 15), (x + 9, base - 12)], slate)
    c.line(x + 7, base - 15, x + 7, base - 17, gold)
    c.line(x + 6, base - 16, x + 8, base - 16, gold)
    c.fill_rect(x - 1, base - 2, x + 1, base, dark)

BESPOKE = {
    "dazhou": [
        ("dazhou-museum", draw_dazhou_museum, 20),
        ("dazhou-stadium", draw_dazhou_stadium, 56),
        ("dazhou-confucius-temple", draw_dazhou_confucius_temple, 94),
        ("dazhou-mosque", draw_dazhou_mosque, 130),
        ("dazhou-church", draw_dazhou_church, 162),
    ]
}
