"""Bespoke landmark portraits for shantou — registered into
BESPOKE_LANDMARKS by the loader at the end of generate_capitals.py.
"""

from _ealib import (
    GREY_TILE,
    RED_WALL,
    STONE,
    TEMPLE_GREEN,
    museum_box,
    pagoda,
    stadium_bowl,
    temple_hall,
)


def draw_shantou_mazu_temple(c, x, base):
    """Shantou Mazu Temple: chinese temple hall — columned body under a heavy hip
    roof with lifted eaves."""
    temple_hall(c, x, base, 15, RED_WALL, TEMPLE_GREEN)


def draw_shantou_museum(c, x, base):
    """Shantou Museum: civic museum — bold horizontal slab, slit windows, plinth."""
    museum_box(c, x, base, 14, STONE, GREY_TILE, "flat")


def draw_shantou_sports_center_stadium(c, x, base):
    """Shantou Sports Center Stadium: modern stadium ring — concrete tiers, roof
    shell, floodlight pylons."""
    stadium_bowl(c, x, base, 25, "partial")


def draw_sun_yat_sen_memorial_pavilion(c, x, base):
    """Sun Yat-sen Memorial Pavilion: open pavilion form — compact columned hall
    under a tiled hip roof."""
    temple_hall(c, x, base, 8, RED_WALL, GREY_TILE, roof_rise=2)


def draw_queshi_pagoda(c, x, base):
    """Queshi Pagoda: multi-eaved pagoda — stacked storeys, flying roofs, finial
    mast."""
    pagoda(c, x, base, 5, 6, RED_WALL, GREY_TILE)


BESPOKE = {
    "shantou": [
        ("shantou-mazu-temple", draw_shantou_mazu_temple, 20),
        ("shantou-museum", draw_shantou_museum, 56),
        ("shantou-sports-center-stadium", draw_shantou_sports_center_stadium, 94),
        ("sun-yat-sen-memorial-pavilion", draw_sun_yat_sen_memorial_pavilion, 130),
        ("queshi-pagoda", draw_queshi_pagoda, 162),
    ]
}
