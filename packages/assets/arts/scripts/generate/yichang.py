"""Bespoke landmark portraits for yichang — registered into
BESPOKE_LANDMARKS by the loader at the end of generate_capitals.py.
"""

from _ealib import (
    GREY_TILE,
    IMPERIAL_YELLOW,
    RED_WALL,
    STONE,
    TEMPLE_GREEN,
    monument_column,
    museum_box,
    pagoda,
    stadium_bowl,
    temple_hall,
)


def draw_three_gorges_dam_monument(c, x, base):
    """Three Gorges Dam Monument: memorial column on a stepped plinth."""
    monument_column(c, x, base, 14)


def draw_natural_pagoda_yichang(c, x, base):
    """Natural Pagoda Yichang: multi-eaved pagoda — stacked storeys, flying roofs,
    finial mast."""
    pagoda(c, x, base, 5, 6, RED_WALL, IMPERIAL_YELLOW)


def draw_yichang_stadium(c, x, base):
    """Yichang Stadium: modern stadium ring — concrete tiers, roof shell,
    floodlight pylons."""
    stadium_bowl(c, x, base, 27, "full")


def draw_qu_yuan_temple(c, x, base):
    """Qu Yuan Temple: chinese temple hall — columned body under a heavy hip roof
    with lifted eaves."""
    temple_hall(c, x, base, 12, RED_WALL, TEMPLE_GREEN)


def draw_chinese_sturgeon_museum(c, x, base):
    """Chinese Sturgeon Museum: civic museum — bold horizontal slab, slit windows,
    plinth."""
    museum_box(c, x, base, 16, STONE, GREY_TILE, "curve")


BESPOKE = {
    "yichang": [
        ("three-gorges-dam-monument", draw_three_gorges_dam_monument, 20),
        ("natural-pagoda-yichang", draw_natural_pagoda_yichang, 56),
        ("yichang-stadium", draw_yichang_stadium, 94),
        ("qu-yuan-temple", draw_qu_yuan_temple, 130),
        ("chinese-sturgeon-museum", draw_chinese_sturgeon_museum, 162),
    ]
}
