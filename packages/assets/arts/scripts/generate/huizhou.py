"""Bespoke landmark portraits for huizhou — registered into
BESPOKE_LANDMARKS by the loader at the end of generate_capitals.py.
"""

from _ealib import (
    GREY_TILE,
    RED_WALL,
    RUST_TILE,
    STONE,
    TEMPLE_GREEN,
    museum_box,
    pagoda,
    stadium_bowl,
    temple_hall,
)


def draw_sizhou_pagoda(c, x, base):
    """Sizhou Pagoda: multi-eaved pagoda — stacked storeys, flying roofs, finial
    mast."""
    pagoda(c, x, base, 4, 7, RED_WALL, RUST_TILE)


def draw_huizhou_west_lake_pavilion(c, x, base):
    """Huizhou West Lake Pavilion: open pavilion form — compact columned hall under
    a tiled hip roof."""
    temple_hall(c, x, base, 9, RED_WALL, TEMPLE_GREEN, roof_rise=2)


def draw_huizhou_museum(c, x, base):
    """Huizhou Museum: civic museum — bold horizontal slab, slit windows, plinth."""
    museum_box(c, x, base, 19, STONE, GREY_TILE, "curve")


def draw_huizhou_olympic_stadium(c, x, base):
    """Huizhou Olympic Stadium: modern stadium ring — concrete tiers, roof shell,
    floodlight pylons."""
    stadium_bowl(c, x, base, 28, "partial")


def draw_dongpo_temple(c, x, base):
    """Dongpo Temple: chinese temple hall — columned body under a heavy hip roof
    with lifted eaves."""
    temple_hall(c, x, base, 12, RED_WALL, GREY_TILE)


BESPOKE = {
    "huizhou": [
        ("sizhou-pagoda", draw_sizhou_pagoda, 20),
        ("huizhou-west-lake-pavilion", draw_huizhou_west_lake_pavilion, 56),
        ("huizhou-museum", draw_huizhou_museum, 94),
        ("huizhou-olympic-stadium", draw_huizhou_olympic_stadium, 130),
        ("dongpo-temple", draw_dongpo_temple, 162),
    ]
}
