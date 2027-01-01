"""Bespoke landmark portraits for ningbo — registered into
BESPOKE_LANDMARKS by the loader at the end of generate_capitals.py.
"""

from _ealib import (
    GREY_TILE,
    IMPERIAL_YELLOW,
    RED_WALL,
    church,
    pagoda,
    rgb,
    stadium_bowl,
    temple_hall,
)


def draw_tianyi_pavilion(c, x, base):
    """Tianyi Pavilion: open pavilion form — compact columned hall under a tiled
    hip roof."""
    temple_hall(c, x, base, 8, RED_WALL, IMPERIAL_YELLOW, roof_rise=2)


def draw_tianfeng_pagoda(c, x, base):
    """Tianfeng Pagoda: multi-eaved pagoda — stacked storeys, flying roofs, finial
    mast."""
    pagoda(c, x, base, 5, 9, RED_WALL, GREY_TILE)


def draw_ningbo_cathedral(c, x, base):
    """Ningbo Cathedral: gabled church nave with spire."""
    church(c, x, base, rgb(216, 200, 170), GREY_TILE, 13)


def draw_ningbo_olympic_sports_centre(c, x, base):
    """Ningbo Olympic Sports Centre: modern stadium ring — concrete tiers, roof
    shell, floodlight pylons."""
    stadium_bowl(c, x, base, 29, "partial")


def draw_king_ashoka_temple(c, x, base):
    """King Ashoka Temple: chinese temple hall — columned body under a heavy hip
    roof with lifted eaves."""
    temple_hall(c, x, base, 14, RED_WALL, GREY_TILE)


BESPOKE = {
    "ningbo": [
        ("tianyi-pavilion", draw_tianyi_pavilion, 20),
        ("tianfeng-pagoda", draw_tianfeng_pagoda, 56),
        ("ningbo-cathedral", draw_ningbo_cathedral, 94),
        ("ningbo-olympic-sports-centre", draw_ningbo_olympic_sports_centre, 130),
        ("king-ashoka-temple", draw_king_ashoka_temple, 162),
    ]
}
