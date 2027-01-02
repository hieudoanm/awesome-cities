"""Bespoke landmark portraits for jinjiang — registered into
BESPOKE_LANDMARKS by the loader at the end of generate_capitals.py.
"""

from _ealib import (
    GREY_TILE,
    IMPERIAL_YELLOW,
    RED_WALL,
    STONE,
    church,
    mosque,
    museum_box,
    rgb,
    stadium_bowl,
    temple_hall,
)


def draw_jinjiang_museum(c, x, base):
    """Jinjiang Museum: the broad curved façade with its red-and-white Maritime
    Silk Road copper relief, wide entry steps and the high side tower."""
    wall = rgb(214, 198, 176)
    red = rgb(166, 70, 48)
    copper = rgb(142, 88, 54)
    glass = rgb(72, 126, 158)
    dark = rgb(104, 92, 80)
    for i in range(4):
        c.fill_rect(x - 10 + i, base - i, x + 10 - i, base - i, dark)
    for dx in range(-8, 7):
        lift = abs(dx + 1) // 4
        c.line(x + dx, base - 4, x + dx, base - 8 + lift, wall)
    c.fill_rect(x - 6, base - 6, x + 4, base - 5, red)
    c.line(x - 6, base - 6, x + 4, base - 6, copper)
    c.fill_rect(x - 2, base - 4, x + 1, base - 2, glass)
    c.fill_rect(x + 7, base - 12, x + 9, base, wall)
    c.fill_rect(x + 7, base - 10, x + 9, base - 9, red)
    c.line(x + 8, base - 12, x + 8, base - 14, copper)


def draw_jinjiang_stadium(c, x, base):
    """Jinjiang Stadium: a coastal sports bowl — white petal-like roof panels
    curling over orange-red seats like a sails-and-brick silhouette."""
    concrete = rgb(178, 174, 162)
    dark = rgb(108, 108, 102)
    orange = rgb(190, 82, 48)
    roof = rgb(232, 230, 220)
    c.fill_ellipse(x, base - 4, 14, 5, concrete)
    c.fill_ellipse(x, base - 4, 11, 3, orange)
    c.fill_ellipse(x, base - 4, 8, 2, rgb(62, 132, 83))
    for ox, h in ((-8, 2), (-3, 4), (2, 5), (7, 3)):
        c.fill_poly([(x + ox - 2, base - 7), (x + ox, base - 8 - h), (x + ox + 3, base - 7)], roof)
        c.line(x + ox - 2, base - 7, x + ox, base - 8 - h, dark)
    c.line(x - 13, base - 6, x + 13, base - 6, dark)


def draw_jinjiang_confucius_temple(c, x, base):
    """Jinjiang Confucius Temple: southern-Fujian ritual architecture — red
    brick walls, granite base and a swallowtail ridge springing upward at both ends."""
    brick = rgb(168, 70, 46)
    red = rgb(142, 52, 38)
    stone = rgb(182, 172, 150)
    tile = rgb(82, 96, 78)
    gold = rgb(228, 175, 55)
    ink = rgb(31, 42, 55)
    c.fill_rect(x - 9, base - 1, x + 9, base, stone)
    c.fill_rect(x - 7, base - 6, x + 7, base - 1, brick)
    for px in range(x - 5, x + 6, 3):
        c.line(px, base - 5, px, base - 1, red)
    c.fill_rect(x - 1, base - 4, x + 1, base - 1, ink)
    c.fill_rect(x - 8, base - 7, x + 8, base - 6, tile)
    c.line(x - 8, base - 7, x - 11, base - 10, tile)
    c.line(x + 8, base - 7, x + 11, base - 10, tile)
    c.line(x - 8, base - 8, x + 8, base - 8, rgb(104, 116, 92))
    c.fill_poly([(x - 8, base - 7), (x, base - 10), (x + 8, base - 7)], tile)
    c.set(x - 11, base - 11, gold)
    c.set(x + 11, base - 11, gold)


def draw_jinjiang_mosque(c, x, base):
    """Jinjiang Mosque: the coastal Hui mosque — whitewashed arched prayer hall,
    green dome and a compact square minaret with a crescent."""
    white = rgb(232, 230, 218)
    dark = rgb(178, 176, 164)
    green = rgb(52, 128, 92)
    teal = rgb(38, 100, 78)
    gold = rgb(228, 175, 55)
    ink = rgb(31, 42, 55)
    c.fill_rect(x - 8, base - 6, x + 7, base, white)
    c.line(x - 8, base - 6, x + 7, base - 6, dark)
    for ax in range(x - 6, x + 6, 3):
        c.fill_rect(ax, base - 4, ax + 1, base - 1, ink)
        c.set(ax, base - 5, ink)
    c.fill_rect(x - 3, base - 8, x + 2, base - 6, white)
    c.fill_ellipse(x, base - 8, 4, 3, green)
    c.line(x, base - 11, x, base - 13, gold)
    c.fill_rect(x + 8, base - 12, x + 10, base, white)
    c.fill_rect(x + 7, base - 9, x + 11, base - 8, teal)
    c.fill_poly([(x + 7, base - 12), (x + 9, base - 15), (x + 11, base - 12)], green)
    c.set(x + 9, base - 16, gold)


def draw_jinjiang_church(c, x, base):
    """Jinjiang Church: a Minnan red-brick church — granite base, lancet windows,
    small octagonal corner spire rising over the gabled nave."""
    brick = rgb(166, 68, 46)
    dark = rgb(112, 48, 36)
    granite = rgb(176, 168, 150)
    slate = rgb(78, 82, 82)
    glass = rgb(70, 122, 160)
    gold = rgb(228, 175, 55)
    c.fill_rect(x - 7, base - 1, x + 7, base, granite)
    c.fill_rect(x - 6, base - 7, x + 5, base - 1, brick)
    c.fill_poly([(x - 7, base - 7), (x, base - 10), (x + 6, base - 7)], slate)
    for wx in (x - 4, x + 1):
        c.fill_rect(wx, base - 4, wx + 1, base - 2, glass)
        c.set(wx, base - 5, glass)
    c.fill_rect(x + 5, base - 12, x + 8, base - 1, brick)
    c.line(x + 8, base - 12, x + 8, base - 1, dark)
    c.fill_poly([(x + 4, base - 12), (x + 6, base - 15), (x + 9, base - 12)], slate)
    c.line(x + 6, base - 15, x + 6, base - 17, gold)
    c.line(x + 5, base - 16, x + 7, base - 16, gold)
    c.fill_rect(x - 1, base - 3, x + 1, base - 1, dark)

BESPOKE = {
    "jinjiang": [
        ("jinjiang-museum", draw_jinjiang_museum, 20),
        ("jinjiang-stadium", draw_jinjiang_stadium, 56),
        ("jinjiang-confucius-temple", draw_jinjiang_confucius_temple, 94),
        ("jinjiang-mosque", draw_jinjiang_mosque, 130),
        ("jinjiang-church", draw_jinjiang_church, 162),
    ]
}
