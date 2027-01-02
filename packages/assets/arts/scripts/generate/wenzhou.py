"""Bespoke landmark portraits for wenzhou — registered into
BESPOKE_LANDMARKS by the loader at the end of generate_capitals.py.
"""

from _ealib import (
    GREY_TILE,
    IMPERIAL_YELLOW,
    RED_WALL,
    STONE,
    museum_box,
    office_slab,
    pagoda,
    rgb,
    stadium_bowl,
    temple_hall,
)


def draw_jiangxin_temple(c, x, base):
    """Jiangxin Temple: the Ou-river island monastery — yellow-roofed hall set
    between the east and west pagodas on their two little peaks."""
    water = rgb(58, 118, 158)
    hill = rgb(78, 120, 76)
    red = rgb(154, 58, 42)
    yellow = rgb(200, 156, 52)
    tile = rgb(78, 82, 76)
    ink = rgb(31, 42, 55)
    c.fill_rect(x - 14, base - 1, x + 14, base, water)
    c.fill_poly([(x - 11, base - 1), (x - 6, base - 5), (x - 1, base - 1)], hill)
    c.fill_poly([(x + 2, base - 1), (x + 7, base - 5), (x + 12, base - 1)], hill)
    for tx in (x - 7, x + 7):
        c.fill_rect(tx - 1, base - 8, tx + 1, base - 5, red)
        c.fill_poly([(tx - 2, base - 8), (tx, base - 10), (tx + 2, base - 8)], tile)
        c.set(tx, base - 11, rgb(228, 175, 55))
    c.fill_rect(x - 3, base - 5, x + 3, base - 1, red)
    c.fill_rect(x - 1, base - 3, x + 1, base - 1, ink)
    c.fill_poly([(x - 5, base - 5), (x, base - 8), (x + 5, base - 5), (x + 4, base - 4), (x - 4, base - 4)], yellow)


def draw_wenzhou_museum(c, x, base):
    """Wenzhou Museum: forms inspired by the Yandang peaks — angular rock-like
    stone entry masses against a simple modern exhibition block."""
    stone = rgb(158, 150, 134)
    dark = rgb(98, 94, 84)
    mass = rgb(184, 180, 168)
    glass = rgb(68, 124, 158)
    c.fill_rect(x - 10, base - 1, x + 10, base, dark)
    c.fill_rect(x - 9, base - 6, x + 8, base - 1, mass)
    c.fill_poly([(x - 9, base - 1), (x - 6, base - 11), (x - 3, base - 7), (x, base - 12), (x + 2, base - 1)], stone)
    c.fill_poly([(x + 1, base - 1), (x + 5, base - 9), (x + 8, base - 5), (x + 8, base - 1)], rgb(142, 136, 122))
    c.fill_rect(x + 2, base - 5, x + 7, base - 2, glass)
    c.fill_rect(x - 1, base - 2, x + 1, base, rgb(31, 42, 55))
    for px in (x - 8, x + 5):
        c.line(px, base - 4, px, base - 2, dark)


def draw_wenzhou_olympic_sports_center(c, x, base):
    """Wenzhou Olympic Sports Center: the floating white seagull roof — wing-tips
    curling north over a blue mosaic bowl, the city's 'dragon eye'."""
    concrete = rgb(174, 172, 162)
    dark = rgb(100, 104, 104)
    blue = rgb(54, 118, 170)
    white = rgb(232, 232, 224)
    glass = rgb(88, 152, 184)
    c.fill_ellipse(x, base - 4, 14, 5, concrete)
    c.fill_ellipse(x, base - 4, 11, 3, blue)
    c.fill_ellipse(x, base - 4, 8, 2, rgb(62, 132, 83))
    c.fill_poly([(x - 14, base - 7), (x - 5, base - 10), (x + 6, base - 9), (x + 14, base - 12), (x + 12, base - 7), (x + 2, base - 7)], white)
    c.fill_poly([(x - 14, base - 7), (x - 10, base - 12), (x - 7, base - 7)], white)
    c.line(x - 10, base - 7, x + 12, base - 7, glass)
    c.line(x + 6, base - 9, x + 14, base - 12, dark)


def draw_wenzhou_world_trade_center(c, x, base):
    """Wenzhou World Trade Center: the 322-metre glass spike — smooth shaft narrowing
    into layered dark petals, a flower-bud crown over the old city."""
    glass = rgb(88, 142, 176)
    darkglass = rgb(48, 86, 118)
    light = rgb(142, 190, 210)
    dark = rgb(42, 66, 88)
    c.fill_rect(x - 3, base - 16, x + 3, base, glass)
    c.line(x, base - 16, x, base, light)
    c.line(x - 3, base - 16, x - 2, base, darkglass)
    c.line(x + 3, base - 16, x + 2, base, darkglass)
    for yy in range(base - 14, base - 1, 3):
        c.line(x - 2, yy, x + 2, yy, darkglass)
    c.fill_poly([(x - 5, base - 16), (x - 2, base - 21), (x, base - 17)], dark)
    c.fill_poly([(x + 5, base - 16), (x + 2, base - 21), (x, base - 17)], dark)
    c.fill_poly([(x - 2, base - 17), (x, base - 23), (x + 2, base - 17)], darkglass)
    c.line(x, base - 23, x, base - 25, rgb(228, 175, 55))


def draw_mochi_pagoda(c, x, base):
    """Mochi Pagoda: Wenzhou's small brick hill pagoda — a very slender seven-storey
    dark-tiled needle on a stone base, eaves tight to the shaft."""
    brick = rgb(142, 88, 58)
    dark = rgb(86, 62, 46)
    tile = rgb(68, 72, 68)
    stone = rgb(180, 172, 152)
    gold = rgb(228, 175, 55)
    c.fill_rect(x - 5, base - 1, x + 5, base, stone)
    y = base - 1
    for tier in range(7):
        w = 5 - tier // 3
        c.fill_rect(x - w // 2, y - 2, x + w // 2, y, brick)
        c.fill_rect(x - w // 2 - 1, y - 2, x + w // 2 + 1, y - 1, tile)
        c.set(x - w // 2 - 1, y - 3, tile)
        c.set(x + w // 2 + 1, y - 3, tile)
        y -= 2
    c.line(x, y, x, y - 2, dark)
    c.set(x, y - 3, gold)

BESPOKE = {
    "wenzhou": [
        ("jiangxin-temple", draw_jiangxin_temple, 20),
        ("wenzhou-museum", draw_wenzhou_museum, 56),
        ("wenzhou-olympic-sports-center", draw_wenzhou_olympic_sports_center, 94),
        ("wenzhou-world-trade-center", draw_wenzhou_world_trade_center, 130),
        ("mochi-pagoda", draw_mochi_pagoda, 162),
    ]
}
