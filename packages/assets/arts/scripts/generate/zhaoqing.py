"""Bespoke landmark portraits for zhaoqing — registered into
BESPOKE_LANDMARKS by the loader at the end of generate_capitals.py.
"""

from _ealib import (
    GREY_TILE,
    IMPERIAL_YELLOW,
    RED_WALL,
    STONE,
    TEMPLE_GREEN,
    arch_bridge,
    museum_box,
    pagoda,
    stadium_bowl,
    temple_hall,
)


def draw_zhaoqing_yuejiang_bridge(c, x, base):
    """Zhaoqing Yuejiang Bridge: multi-arched stone bridge over the water."""
    arch_bridge(c, x, base, 24, 3)


def draw_zhaoqing_museum(c, x, base):
    """Zhaoqing Museum: civic museum — bold horizontal slab, slit windows, plinth."""
    museum_box(c, x, base, 14, STONE, GREY_TILE, "flat")


def draw_zhaoqing_stadium(c, x, base):
    """Zhaoqing Stadium: modern stadium ring — concrete tiers, roof shell,
    floodlight pylons."""
    stadium_bowl(c, x, base, 24, "partial")


def draw_zhaoqing_confucius_temple(c, x, base):
    """Zhaoqing Confucius Temple: chinese temple hall — columned body under a heavy
    hip roof with lifted eaves."""
    temple_hall(c, x, base, 13, RED_WALL, IMPERIAL_YELLOW)


def draw_chongxi_pagoda(c, x, base):
    """Chongxi Pagoda: multi-eaved pagoda — stacked storeys, flying roofs, finial
    mast."""
    pagoda(c, x, base, 6, 7, RED_WALL, TEMPLE_GREEN)


BESPOKE = {
    "zhaoqing": [
        ("zhaoqing-yuejiang-bridge", draw_zhaoqing_yuejiang_bridge, 20),
        ("zhaoqing-museum", draw_zhaoqing_museum, 56),
        ("zhaoqing-stadium", draw_zhaoqing_stadium, 94),
        ("zhaoqing-confucius-temple", draw_zhaoqing_confucius_temple, 130),
        ("chongxi-pagoda", draw_chongxi_pagoda, 162),
    ]
}
