"""Bespoke landmark portraits for nantong — registered into
BESPOKE_LANDMARKS by the loader at the end of generate_capitals.py.
"""

from _ealib import (
    GREY_TILE,
    IMPERIAL_YELLOW,
    RED_WALL,
    RUST_TILE,
    STONE,
    gate_tower,
    museum_box,
    pagoda,
    stadium_bowl,
    temple_hall,
)


def draw_nantong_museum(c, x, base):
    """Nantong Museum: civic museum — bold horizontal slab, slit windows, plinth."""
    museum_box(c, x, base, 19, STONE, GREY_TILE, "curve")


def draw_langshan_temple(c, x, base):
    """Langshan Temple: chinese temple hall — columned body under a heavy hip roof
    with lifted eaves."""
    temple_hall(c, x, base, 13, RED_WALL, IMPERIAL_YELLOW)


def draw_nantong_sports_exhibition_center(c, x, base):
    """Nantong Sports Exhibition Center: modern stadium ring — concrete tiers, roof
    shell, floodlight pylons."""
    stadium_bowl(c, x, base, 24, "partial")


def draw_wenfeng_pagoda(c, x, base):
    """Wenfeng Pagoda: multi-eaved pagoda — stacked storeys, flying roofs, finial
    mast."""
    pagoda(c, x, base, 6, 7, RED_WALL, RUST_TILE)


def draw_nantong_bell_tower(c, x, base):
    """Nantong Bell Tower: multi-tier tower on an arched brick base."""
    gate_tower(c, x, base, 7, 2)


BESPOKE = {
    "nantong": [
        ("nantong-museum", draw_nantong_museum, 20),
        ("langshan-temple", draw_langshan_temple, 56),
        ("nantong-sports-exhibition-center", draw_nantong_sports_exhibition_center, 94),
        ("wenfeng-pagoda", draw_wenfeng_pagoda, 130),
        ("nantong-bell-tower", draw_nantong_bell_tower, 162),
    ]
}
