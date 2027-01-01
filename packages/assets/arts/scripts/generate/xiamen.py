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
    """Gulangyu Sunlight Rock: heritage waterside scene — whitewashed walls, dark
    tiled roofs."""
    ancient_town(c, x, base, 16)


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
    """Xiamen Stadium: modern stadium ring — concrete tiers, roof shell, floodlight
    pylons."""
    stadium_bowl(c, x, base, 28, "partial")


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
