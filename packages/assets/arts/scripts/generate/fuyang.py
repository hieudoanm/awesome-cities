"""Bespoke landmark portraits for fuyang — registered into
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


def draw_fuyang_museum(c, x, base):
    """Fuyang Museum: 'a stone splitting open, revealing jade' — three squared
    grey monoliths parted by luminous pale-green seams."""
    stone = rgb(154, 154, 146)
    dark = rgb(104, 106, 102)
    jade = rgb(150, 210, 184)
    light = rgb(204, 238, 220)
    c.fill_rect(x - 11, base - 1, x + 11, base, dark)
    c.fill_poly([(x - 10, base), (x - 9, base - 9), (x - 3, base - 10), (x - 2, base)], stone)
    c.fill_poly([(x - 2, base), (x - 1, base - 11), (x + 2, base - 11), (x + 2, base)], jade)
    c.fill_poly([(x + 2, base), (x + 3, base - 10), (x + 9, base - 8), (x + 10, base)], stone)
    c.line(x - 1, base - 10, x + 1, base - 2, light)
    for px in (x - 7, x - 4, x + 5, x + 8):
        c.line(px, base - 7, px, base - 3, dark)
    c.fill_rect(x - 1, base - 2, x + 1, base, rgb(31, 42, 55))


def draw_fuyang_stadium(c, x, base):
    """Fuyang Stadium: the new sports-centre bowl — white ribbon roof floating
    above a blue seat ring, the ends opening toward the city."""
    concrete = rgb(176, 174, 164)
    dark = rgb(106, 110, 112)
    blue = rgb(62, 116, 174)
    roof = rgb(232, 230, 222)
    c.fill_ellipse(x, base - 4, 14, 5, concrete)
    c.fill_ellipse(x, base - 4, 11, 3, blue)
    c.fill_ellipse(x, base - 4, 8, 2, rgb(62, 132, 83))
    for dx in range(-12, 13):
        lift = abs(dx) // 5
        c.line(x + dx, base - 8 - lift, x + dx, base - 6 - lift, roof)
    c.line(x - 12, base - 8, x + 12, base - 8, dark)
    c.fill_rect(x - 3, base - 10, x + 3, base - 9, roof)
    for mx in (x - 13, x + 13):
        c.line(mx, base, mx, base - 10, dark)
        c.set(mx, base - 11, rgb(238, 232, 190))


def draw_fuyang_confucius_temple(c, x, base):
    """Fuyang Confucius Temple: the Taihe Dacheng hall type — a five-bay
    brick-and-timber hall on a square plinth, single broad hip-and-gable roof."""
    red = rgb(150, 58, 44)
    timber = rgb(112, 68, 44)
    tile = rgb(92, 92, 86)
    stone = rgb(188, 180, 162)
    ink = rgb(31, 42, 55)
    c.fill_rect(x - 9, base - 1, x + 9, base, stone)
    c.fill_rect(x - 7, base - 6, x + 7, base - 1, red)
    for px in range(x - 6, x + 7, 3):
        c.line(px, base - 6, px, base - 1, timber)
    for wx in (x - 4, x, x + 4):
        c.fill_rect(wx - 1, base - 4, wx, base - 1, ink)
    c.fill_rect(x - 8, base - 7, x + 8, base - 6, timber)
    c.fill_poly([(x - 9, base - 7), (x, base - 11), (x + 9, base - 7), (x + 7, base - 6), (x - 7, base - 6)], tile)
    c.line(x - 4, base - 9, x + 4, base - 9, rgb(126, 124, 112))


def draw_fuyang_mosque(c, x, base):
    """Fuyang Mosque: a Huai-plain Hui prayer hall — brick courtyard façade,
    green tiled roof and a small crescent-topped moon tower."""
    brick = rgb(190, 154, 112)
    timber = rgb(126, 82, 54)
    green = rgb(70, 132, 88)
    dark = rgb(52, 96, 66)
    gold = rgb(228, 175, 55)
    c.fill_rect(x - 8, base - 5, x + 7, base, brick)
    for wx in range(x - 6, x + 6, 3):
        c.fill_rect(wx, base - 3, wx + 1, base - 1, timber)
    c.fill_poly([(x - 9, base - 5), (x, base - 8), (x + 8, base - 5)], green)
    c.line(x - 8, base - 5, x + 8, base - 5, dark)
    c.fill_rect(x - 2, base - 10, x + 2, base - 5, brick)
    c.fill_poly([(x - 3, base - 10), (x, base - 13), (x + 3, base - 10)], green)
    c.line(x, base - 13, x, base - 15, gold)
    c.set(x, base - 16, gold)
    c.fill_rect(x - 1, base - 3, x + 1, base, rgb(31, 42, 55))


def draw_fuyang_christian_church(c, x, base):
    """Fuyang Christian Church: red-brick Gothic revival front — pointed central
    tower, round rose window and narrow paired nave windows."""
    brick = rgb(158, 72, 52)
    dark = rgb(108, 48, 36)
    slate = rgb(78, 82, 88)
    glass = rgb(70, 124, 164)
    gold = rgb(228, 175, 55)
    c.fill_rect(x - 7, base - 6, x + 7, base, brick)
    c.fill_poly([(x - 7, base - 6), (x, base - 10), (x + 7, base - 6)], slate)
    c.fill_rect(x - 2, base - 13, x + 2, base - 6, brick)
    c.line(x + 2, base - 13, x + 2, base - 6, dark)
    c.fill_poly([(x - 3, base - 13), (x, base - 17), (x + 3, base - 13)], slate)
    c.line(x, base - 17, x, base - 19, gold)
    c.line(x - 1, base - 18, x + 1, base - 18, gold)
    c.fill_circle(x, base - 8, 1, glass)
    for wx in (x - 5, x + 4):
        c.fill_rect(wx, base - 4, wx + 1, base - 2, glass)
        c.set(wx, base - 5, glass)
    c.fill_rect(x - 1, base - 2, x + 1, base, dark)

BESPOKE = {
    "fuyang": [
        ("fuyang-museum", draw_fuyang_museum, 20),
        ("fuyang-stadium", draw_fuyang_stadium, 56),
        ("fuyang-confucius-temple", draw_fuyang_confucius_temple, 94),
        ("fuyang-mosque", draw_fuyang_mosque, 130),
        ("fuyang-christian-church", draw_fuyang_christian_church, 162),
    ]
}
