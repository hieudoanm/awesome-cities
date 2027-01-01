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
    """Jiangxin Temple: chinese temple hall — columned body under a heavy hip roof
    with lifted eaves."""
    temple_hall(c, x, base, 11, RED_WALL, IMPERIAL_YELLOW)


def draw_wenzhou_museum(c, x, base):
    """Wenzhou Museum: civic museum — bold horizontal slab, slit windows, plinth."""
    museum_box(c, x, base, 17, STONE, GREY_TILE, "flat")


def draw_wenzhou_olympic_sports_center(c, x, base):
    """Wenzhou Olympic Sports Center: modern stadium ring — concrete tiers, roof
    shell, floodlight pylons."""
    stadium_bowl(c, x, base, 29, "partial")


def draw_wenzhou_world_trade_center(c, x, base):
    """Wenzhou World Trade Center: civic slab block — regular window grid."""
    office_slab(c, x, base, 14, 8, rgb(210, 204, 194))


def draw_mochi_pagoda(c, x, base):
    """Mochi Pagoda: multi-eaved pagoda — stacked storeys, flying roofs, finial mast."""
    pagoda(c, x, base, 5, 7, RED_WALL, GREY_TILE)


BESPOKE = {
    "wenzhou": [
        ("jiangxin-temple", draw_jiangxin_temple, 20),
        ("wenzhou-museum", draw_wenzhou_museum, 56),
        ("wenzhou-olympic-sports-center", draw_wenzhou_olympic_sports_center, 94),
        ("wenzhou-world-trade-center", draw_wenzhou_world_trade_center, 130),
        ("mochi-pagoda", draw_mochi_pagoda, 162),
    ]
}
