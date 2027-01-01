"""Bespoke landmark portraits for nanhai — registered into
BESPOKE_LANDMARKS by the loader at the end of generate_capitals.py.
"""

from _ealib import (
    GREY_TILE,
    IMPERIAL_YELLOW,
    RED_WALL,
    STONE,
    TEMPLE_GREEN,
    museum_box,
    pagoda,
    stadium_bowl,
    temple_hall,
)


def draw_xiqiao_mountain_temple(c, x, base):
    """Xiqiao Mountain Temple: chinese temple hall — columned body under a heavy
    hip roof with lifted eaves."""
    temple_hall(c, x, base, 12, RED_WALL, IMPERIAL_YELLOW)


def draw_nanhai_guanyin_temple(c, x, base):
    """Nanhai Guanyin Temple: chinese temple hall — columned body under a heavy hip
    roof with lifted eaves."""
    temple_hall(c, x, base, 13, RED_WALL, TEMPLE_GREEN)


def draw_nanhai_museum(c, x, base):
    """Nanhai Museum: civic museum — bold horizontal slab, slit windows, plinth."""
    museum_box(c, x, base, 19, STONE, GREY_TILE, "curve")


def draw_nanhai_sports_center_stadium(c, x, base):
    """Nanhai Sports Center Stadium: modern stadium ring — concrete tiers, roof
    shell, floodlight pylons."""
    stadium_bowl(c, x, base, 27, "full")


def draw_kangshan_pagoda(c, x, base):
    """Kangshan Pagoda: multi-eaved pagoda — stacked storeys, flying roofs, finial
    mast."""
    pagoda(c, x, base, 3, 6, RED_WALL, GREY_TILE)


BESPOKE = {
    "nanhai": [
        ("xiqiao-mountain-temple", draw_xiqiao_mountain_temple, 20),
        ("nanhai-guanyin-temple", draw_nanhai_guanyin_temple, 56),
        ("nanhai-museum", draw_nanhai_museum, 94),
        ("nanhai-sports-center-stadium", draw_nanhai_sports_center_stadium, 130),
        ("kangshan-pagoda", draw_kangshan_pagoda, 162),
    ]
}
