"""Bespoke landmark portraits for kunming — registered into
BESPOKE_LANDMARKS by the loader at the end of generate_capitals.py.
"""

from _ealib import (
    GREY_TILE,
    IMPERIAL_YELLOW,
    RED_WALL,
    TEMPLE_GREEN,
    pagoda,
    stadium_bowl,
    temple_hall,
)


def draw_golden_temple_kunming(c, x, base):
    """Golden Temple Kunming: chinese temple hall — columned body under a heavy hip
    roof with lifted eaves."""
    temple_hall(c, x, base, 13, RED_WALL, GREY_TILE)


def draw_yuantong_temple(c, x, base):
    """Yuantong Temple: chinese temple hall — columned body under a heavy hip roof
    with lifted eaves."""
    temple_hall(c, x, base, 11, RED_WALL, TEMPLE_GREEN)


def draw_east_and_west_pagodas_kunming(c, x, base):
    """East and West Pagodas Kunming: multi-eaved pagoda — stacked storeys, flying
    roofs, finial mast."""
    pagoda(c, x, base, 4, 6, RED_WALL, IMPERIAL_YELLOW)


def draw_kunming_stadium(c, x, base):
    """Kunming Stadium: modern stadium ring — concrete tiers, roof shell,
    floodlight pylons."""
    stadium_bowl(c, x, base, 28, "partial")


def draw_daguan_pavilion(c, x, base):
    """Daguan Pavilion: open pavilion form — compact columned hall under a tiled
    hip roof."""
    temple_hall(c, x, base, 7, RED_WALL, IMPERIAL_YELLOW, roof_rise=2)


BESPOKE = {
    "kunming": [
        ("golden-temple-kunming", draw_golden_temple_kunming, 20),
        ("yuantong-temple", draw_yuantong_temple, 56),
        ("east-and-west-pagodas-kunming", draw_east_and_west_pagodas_kunming, 94),
        ("kunming-stadium", draw_kunming_stadium, 130),
        ("daguan-pavilion", draw_daguan_pavilion, 162),
    ]
}
