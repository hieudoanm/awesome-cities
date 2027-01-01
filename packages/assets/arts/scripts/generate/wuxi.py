"""Bespoke landmark portraits for wuxi — registered into
BESPOKE_LANDMARKS by the loader at the end of generate_capitals.py.
"""

from _ealib import (
    GREY_TILE,
    IMPERIAL_YELLOW,
    RED_WALL,
    pagoda,
    rgb,
    shade,
    stadium_bowl,
    temple_hall,
)


def draw_grand_buddha_at_ling_shan(c, x, base):
    """Grand Buddha at Ling Shan: the colossal standing bronze — upright figure
    with raised hand on the lotus pedestal, mountain behind."""
    bronze = rgb(150, 116, 72)
    dark = rgb(116, 88, 54)
    stone = rgb(196, 188, 172)
    # lotus pedestal tiers
    c.fill_rect(x - 4, base - 1, x + 4, base, stone)
    c.fill_rect(x - 3, base - 2, x + 3, base - 1, shade(stone, 0.9))
    # robe mass
    c.fill_poly(
        [(x - 3, base - 2), (x - 1, base - 10), (x + 1, base - 10), (x + 3, base - 2)],
        bronze,
    )
    # head + ushnisha
    c.fill_rect(x - 1, base - 12, x + 1, base - 10, bronze)
    c.set(x, base - 13, bronze)
    # raised right hand — the abhaya mudra
    c.set(x + 2, base - 10, bronze)
    c.set(x + 3, base - 11, bronze)
    # robe fold lines
    c.line(x - 1, base - 8, x - 1, base - 3, dark)
    c.line(x + 1, base - 8, x + 1, base - 3, dark)


def draw_huishan_temple_pagoda(c, x, base):
    """Huishan Temple Pagoda: multi-eaved pagoda — stacked storeys, flying roofs,
    finial mast."""
    pagoda(c, x, base, 6, 7, RED_WALL, IMPERIAL_YELLOW)


def draw_nanchan_temple(c, x, base):
    """Nanchan Temple: chinese temple hall — columned body under a heavy hip roof
    with lifted eaves."""
    temple_hall(c, x, base, 13, RED_WALL, GREY_TILE)


def draw_wuxi_olympic_stadium(c, x, base):
    """Wuxi Olympic Stadium: modern stadium ring — concrete tiers, roof shell,
    floodlight pylons."""
    stadium_bowl(c, x, base, 28, "partial")


def draw_taihu_lake_pavilion(c, x, base):
    """Taihu Lake Pavilion: open pavilion form — compact columned hall under a
    tiled hip roof."""
    temple_hall(c, x, base, 9, RED_WALL, IMPERIAL_YELLOW, roof_rise=2)


BESPOKE = {
    "wuxi": [
        ("grand-buddha-at-ling-shan", draw_grand_buddha_at_ling_shan, 20),
        ("huishan-temple-pagoda", draw_huishan_temple_pagoda, 56),
        ("nanchan-temple", draw_nanchan_temple, 94),
        ("wuxi-olympic-stadium", draw_wuxi_olympic_stadium, 130),
        ("taihu-lake-pavilion", draw_taihu_lake_pavilion, 162),
    ]
}
