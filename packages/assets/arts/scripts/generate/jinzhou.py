"""Bespoke landmark portraits for jinzhou — registered into
BESPOKE_LANDMARKS by the loader at the end of generate_capitals.py.
"""

from _ealib import (
    GREY_TILE,
    IMPERIAL_YELLOW,
    RED_WALL,
    RUST_TILE,
    STONE,
    museum_box,
    pagoda,
    stadium_bowl,
    temple_hall,
)


def draw_guangji_temple_pagoda_jinzhou(c, x, base):
    """Guangji Temple Pagoda Jinzhou: multi-eaved pagoda — stacked storeys, flying
    roofs, finial mast."""
    pagoda(c, x, base, 3, 9, RED_WALL, RUST_TILE)


def draw_jinzhou_museum(c, x, base):
    """Jinzhou Museum: civic museum — bold horizontal slab, slit windows, plinth."""
    museum_box(c, x, base, 18, STONE, GREY_TILE, "pitch")


def draw_jinzhou_stadium(c, x, base):
    """Jinzhou Stadium: modern stadium ring — concrete tiers, roof shell,
    floodlight pylons."""
    stadium_bowl(c, x, base, 25, "full")


def draw_fengguo_temple(c, x, base):
    """Fengguo Temple: chinese temple hall — columned body under a heavy hip roof
    with lifted eaves."""
    temple_hall(c, x, base, 15, RED_WALL, IMPERIAL_YELLOW)


def draw_jinzhou_confucius_temple(c, x, base):
    """Jinzhou Confucius Temple: chinese temple hall — columned body under a heavy
    hip roof with lifted eaves."""
    temple_hall(c, x, base, 11, RED_WALL, GREY_TILE)


BESPOKE = {
    "jinzhou": [
        ("guangji-temple-pagoda-jinzhou", draw_guangji_temple_pagoda_jinzhou, 20),
        ("jinzhou-museum", draw_jinzhou_museum, 56),
        ("jinzhou-stadium", draw_jinzhou_stadium, 94),
        ("fengguo-temple", draw_fengguo_temple, 130),
        ("jinzhou-confucius-temple", draw_jinzhou_confucius_temple, 162),
    ]
}
