"""Bespoke landmark portraits for weifang — registered into
BESPOKE_LANDMARKS by the loader at the end of generate_capitals.py.
"""

from _ealib import (
    GREY_TILE,
    IMPERIAL_YELLOW,
    RED_WALL,
    STONE,
    ancient_town,
    museum_box,
    pagoda,
    stadium_bowl,
    temple_hall,
)


def draw_weifang_world_kite_museum(c, x, base):
    """Weifang World Kite Museum: civic museum — bold horizontal slab, slit
    windows, plinth."""
    museum_box(c, x, base, 17, STONE, GREY_TILE, "flat")


def draw_shihu_garden(c, x, base):
    """Shihu Garden: heritage waterside scene — whitewashed walls, dark tiled roofs."""
    ancient_town(c, x, base, 16)


def draw_weifang_sports_center_stadium(c, x, base):
    """Weifang Sports Center Stadium: modern stadium ring — concrete tiers, roof
    shell, floodlight pylons."""
    stadium_bowl(c, x, base, 29, "full")


def draw_wenxing_pagoda(c, x, base):
    """Wenxing Pagoda: multi-eaved pagoda — stacked storeys, flying roofs, finial
    mast."""
    pagoda(c, x, base, 5, 8, RED_WALL, IMPERIAL_YELLOW)


def draw_weifang_confucius_temple(c, x, base):
    """Weifang Confucius Temple: chinese temple hall — columned body under a heavy
    hip roof with lifted eaves."""
    temple_hall(c, x, base, 14, RED_WALL, GREY_TILE)


BESPOKE = {
    "weifang": [
        ("weifang-world-kite-museum", draw_weifang_world_kite_museum, 20),
        ("shihu-garden", draw_shihu_garden, 56),
        ("weifang-sports-center-stadium", draw_weifang_sports_center_stadium, 94),
        ("wenxing-pagoda", draw_wenxing_pagoda, 130),
        ("weifang-confucius-temple", draw_weifang_confucius_temple, 162),
    ]
}
