"""Bespoke landmark portraits for xiamen — registered into
BESPOKE_LANDMARKS by the loader at the end of generate_capitals.py.
"""

from _ealib import (
    IMPERIAL_YELLOW,
    RED_WALL,
    ancient_town,
    city_wall,
    rgb,
    stadium_bowl,
    temple_hall,
)


def draw_nanputuo_temple(c, x, base):
    """Nanputuo Temple: xiamen's seaside buddhist temple — halls in imperial-yellow
    roofs climbing toward wulao peak."""
    temple_hall(c, x, base, 13, RED_WALL, IMPERIAL_YELLOW)
    hill = rgb(108, 130, 88)
    c.set(x + 9, base - 1, hill)
    c.set(x + 10, base - 1, hill)
    c.set(x + 9, base - 2, hill)


def draw_gulangyu_sunlight_rock(c, x, base):
    """Gulangyu Sunlight Rock: the huge granite boulder crowning Gulangyu island,
    with a tiny lookout and green trees clinging to its sides."""
    granite = rgb(168, 152, 132)
    dark = rgb(104, 92, 78)
    green = rgb(72, 122, 72)
    rail = rgb(32, 28, 26)
    # two massive weathered stone masses leaning together
    c.fill_poly([(x - 12, base), (x - 10, base - 10), (x - 4, base - 16), (x + 1, base - 13), (x + 3, base)], granite)
    c.fill_poly([(x - 1, base), (x + 2, base - 15), (x + 8, base - 18), (x + 12, base - 9), (x + 13, base)], granite)
    # cracks and sunlit facets
    c.line(x - 5, base - 14, x - 6, base - 4, dark)
    c.line(x + 7, base - 16, x + 5, base - 4, dark)
    c.line(x - 1, base - 12, x + 1, base - 3, dark)
    # clinging vegetation
    for tx, ty in [(x - 11, base - 3), (x - 9, base - 8), (x + 11, base - 5), (x + 4, base - 1)]:
        c.fill_circle(tx, ty, 1, green)
    # minute lookout rails at the summit
    c.line(x + 4, base - 18, x + 10, base - 18, rail)
    for px in range(x + 4, x + 11, 2):
        c.line(px, base - 18, px, base - 16, rail)

def draw_xiamen_international_center(c, x, base):
    """Xiamen International Center: the strait-side twin-crown tower — glass shaft
    with the bifurcated top."""
    glass = rgb(150, 176, 200)
    dark = rgb(110, 138, 164)
    widths = [4, 4, 4, 3, 3, 3, 3, 2, 2]
    y = base
    for i, w in enumerate(widths):
        c.fill_rect(x - w, y - 1, x + w, y - 1, glass)
        if i % 3 == 0:
            c.line(x - w, y - 1, x + w, y - 1, dark)
        y -= 1
    c.line(x - 1, y, x - 1, y - 2, glass)
    c.line(x + 1, y, x + 1, y - 2, glass)
    c.set(x - 1, y - 3, dark)
    c.set(x + 1, y - 3, dark)


def draw_xiamen_stadium(c, x, base):
    """Xiamen Stadium: the egret-wing arena — white petal-like roof panels
    opening around a green coastal stadium bowl."""
    white = rgb(238, 238, 226)
    blue = rgb(112, 156, 172)
    green = rgb(58, 132, 72)
    dark = rgb(92, 118, 126)
    c.fill_ellipse(x, base - 5, 14, 6, white)
    c.fill_ellipse(x, base - 5, 10, 4, blue)
    c.fill_ellipse(x, base - 5, 7, 2, green)
    c.fill_rect(x - 7, base - 5, x + 7, base - 3, green)
    # radiating egret petals around the roof rim
    for px in range(x - 11, x + 12, 4):
        c.fill_poly([(px, base - 8), (px + 2, base - 14), (px + 4, base - 8)], white)
        c.line(px + 2, base - 13, px + 2, base - 8, dark)

def draw_hulishan_fortress(c, x, base):
    """Hulishan Fortress: the coastal gun battery of xiamen — granite walls, the
    krupp cannon platform facing the strait."""
    city_wall(c, x, base, 14, 5)


BESPOKE = {
    "xiamen": [
        ("nanputuo-temple", draw_nanputuo_temple, 20),
        ("gulangyu-sunlight-rock", draw_gulangyu_sunlight_rock, 56),
        ("xiamen-international-center", draw_xiamen_international_center, 94),
        ("xiamen-stadium", draw_xiamen_stadium, 130),
        ("hulishan-fortress", draw_hulishan_fortress, 162),
    ]
}
