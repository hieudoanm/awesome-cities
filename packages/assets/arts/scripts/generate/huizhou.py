"""Bespoke landmark portraits for huizhou — registered into
BESPOKE_LANDMARKS by the loader at the end of generate_capitals.py.
"""

from _ealib import (
    rgb,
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
    temple_hall(c, x, base, 12, rgb(165, 59, 48), rgb(203, 172, 60), roof_rise=4)


def draw_huizhou_museum(c, x, base):
    """Huizhou Museum: civic museum — bold horizontal slab, slit windows, plinth."""
    museum_box(c, x, base, 17, rgb(193, 179, 164), rgb(115, 107, 110), "curve")


def draw_huizhou_olympic_stadium(c, x, base):
    """Huizhou Olympic Stadium: modern stadium ring — concrete tiers, roof shell,
    floodlight pylons."""
    stadium_bowl(c, x, base, 31, "full", shell=rgb(221, 205, 190), band=rgb(74, 132, 92))


def draw_dongpo_temple(c, x, base):
    """Dongpo Temple: chinese temple hall — columned body under a heavy hip roof
    with lifted eaves."""
    temple_hall(c, x, base, 12, rgb(180, 66, 54), rgb(154, 86, 59), roof_rise=3)


BESPOKE = {
    "huizhou": [
        ("sizhou-pagoda", draw_sizhou_pagoda, 20),
        ("huizhou-west-lake-pavilion", draw_huizhou_west_lake_pavilion, 56),
        ("huizhou-museum", draw_huizhou_museum, 94),
        ("huizhou-olympic-stadium", draw_huizhou_olympic_stadium, 130),
        ("dongpo-temple", draw_dongpo_temple, 162),
    ]
}
