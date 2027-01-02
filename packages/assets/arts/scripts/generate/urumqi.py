"""Bespoke landmark portraits for urumqi — registered into
BESPOKE_LANDMARKS by the loader at the end of generate_capitals.py.
"""

from _ealib import (
    RED_WALL,
    TEMPLE_GREEN,
    monument_column,
    mosque,
    pagoda,
    rgb,
    stadium_bowl,
    tower_block,
)


def draw_grand_bazaar_urumqi_tower(c, x, base):
    """Grand Bazaar Urumqi Tower: the 70-metre Silk Road Tower — tapering fired-
    brick minaret with geometric bands, Kalyan-like crown and bazaar arches below."""
    brick = rgb(172, 92, 58)
    dark = rgb(116, 62, 42)
    cream = rgb(224, 204, 164)
    blue = rgb(56, 116, 156)
    gold = rgb(228, 175, 55)
    ink = rgb(31, 42, 55)
    c.fill_rect(x - 10, base - 4, x + 10, base, cream)
    for ax in range(x - 8, x + 9, 4):
        c.fill_rect(ax, base - 3, ax + 1, base, ink)
        c.set(ax, base - 4, ink)
    c.fill_rect(x - 3, base - 15, x + 3, base - 4, brick)
    c.fill_rect(x - 4, base - 11, x + 4, base - 10, dark)
    c.fill_rect(x - 4, base - 8, x + 4, base - 7, cream)
    c.fill_rect(x - 2, base - 18, x + 2, base - 15, brick)
    c.fill_rect(x - 3, base - 18, x + 3, base - 17, blue)
    c.fill_poly([(x - 3, base - 18), (x, base - 21), (x + 3, base - 18)], cream)
    c.line(x, base - 21, x, base - 23, gold)
    for yy in (base - 14, base - 12, base - 9):
        c.line(x - 2, yy, x + 2, yy, cream)


def draw_red_hill_pagoda_urumqi(c, x, base):
    """Red Hill Pagoda Urumqi: multi-eaved pagoda — stacked storeys, flying roofs,
    finial mast."""
    pagoda(c, x, base, 4, 7, RED_WALL, TEMPLE_GREEN)


def draw_shaanxi_grand_mosque_urumqi(c, x, base):
    """Shaanxi Grand Mosque Urumqi: rare Chinese palace-form mosque — red timber
    columns, green glazed hip roofs and the double-eaved octagonal moon tower."""
    red = rgb(150, 58, 42)
    dark = rgb(100, 40, 30)
    green = rgb(58, 126, 82)
    deep = rgb(40, 88, 58)
    stone = rgb(184, 174, 152)
    gold = rgb(228, 175, 55)
    c.fill_rect(x - 9, base - 1, x + 9, base, stone)
    c.fill_rect(x - 8, base - 5, x + 4, base - 1, red)
    for px in range(x - 7, x + 4, 2):
        c.line(px, base - 4, px, base - 1, dark)
    c.fill_poly([(x - 10, base - 5), (x - 2, base - 9), (x + 5, base - 5), (x + 3, base - 4), (x - 8, base - 4)], green)
    c.line(x - 8, base - 6, x + 4, base - 6, deep)
    c.fill_rect(x + 4, base - 10, x + 8, base - 1, red)
    c.fill_poly([(x + 3, base - 10), (x + 6, base - 13), (x + 9, base - 10)], green)
    c.fill_poly([(x + 3, base - 13), (x + 6, base - 16), (x + 9, base - 13)], deep)
    c.line(x + 6, base - 16, x + 6, base - 18, gold)
    c.set(x + 6, base - 19, gold)


def draw_xinjiang_sports_centre(c, x, base):
    """Xinjiang Sports Centre: the snow-lotus arena — a round domed hall whose
    thirteen white petals symbolize Xinjiang's peoples."""
    white = rgb(232, 234, 228)
    shade = rgb(178, 188, 188)
    blue = rgb(82, 132, 164)
    dark = rgb(96, 106, 108)
    glass = rgb(64, 122, 156)
    c.fill_rect(x - 11, base - 3, x + 11, base, glass)
    c.fill_rect(x - 11, base - 2, x + 11, base, dark)
    for ox in range(-8, 9, 2):
        tip = base - 10 - (3 - abs(ox) // 4)
        c.fill_poly([(x + ox - 2, base - 3), (x + ox, tip), (x + ox + 2, base - 3)], white if ox % 4 == 0 else shade)
    c.fill_ellipse(x, base - 5, 10, 5, white)
    c.fill_ellipse(x, base - 5, 5, 2, shade)
    c.line(x - 10, base - 3, x + 10, base - 3, blue)


def draw_peoples_monument_urumqi(c, x, base):
    """Peoples Monument Urumqi: the People's Square memorial — pale rectangular
    stele on red granite steps, crowned by the small gold star of liberation."""
    stone = rgb(214, 208, 190)
    dark = rgb(154, 146, 128)
    red = rgb(142, 54, 42)
    gold = rgb(228, 175, 55)
    ink = rgb(31, 42, 55)
    c.fill_rect(x - 7, base - 1, x + 7, base, red)
    c.fill_rect(x - 5, base - 3, x + 5, base - 1, dark)
    c.fill_rect(x - 3, base - 14, x + 3, base - 3, stone)
    c.fill_rect(x - 4, base - 6, x + 4, base - 5, dark)
    c.fill_rect(x - 2, base - 10, x + 2, base - 8, ink)
    c.fill_rect(x - 1, base - 17, x + 1, base - 14, stone)
    c.fill_poly([(x, base - 20), (x - 2, base - 16), (x + 2, base - 16)], gold)
    c.set(x, base - 16, gold)

BESPOKE = {
    "urumqi": [
        ("grand-bazaar-urumqi-tower", draw_grand_bazaar_urumqi_tower, 20),
        ("red-hill-pagoda-urumqi", draw_red_hill_pagoda_urumqi, 56),
        ("shaanxi-grand-mosque-urumqi", draw_shaanxi_grand_mosque_urumqi, 94),
        ("xinjiang-sports-centre", draw_xinjiang_sports_centre, 130),
        ("peoples-monument-urumqi", draw_peoples_monument_urumqi, 162),
    ]
}
