"""Bespoke landmark portraits for chengtangcun — registered into
BESPOKE_LANDMARKS by the loader at the end of generate_capitals.py.
"""

from _ealib import (
    GREY_TILE,
    RED_WALL,
    STONE,
    church,
    museum_box,
    pagoda,
    rgb,
    stadium_bowl,
    temple_hall,
)


def draw_tengzhou_museum(c, x, base):
    """Tengzhou Museum: civic museum — bold horizontal slab, slit windows, plinth."""
    museum_box(c, x, base, 17, STONE, GREY_TILE, "flat")


def draw_tengzhou_olympic_center_stadium(c, x, base):
    """Tengzhou Olympic Center Stadium: modern stadium ring — concrete tiers, roof
    shell, floodlight pylons."""
    stadium_bowl(c, x, base, 31, "full")


def draw_tengzhou_pagoda(c, x, base):
    """Tengzhou Pagoda: multi-eaved pagoda — stacked storeys, flying roofs, finial
    mast."""
    pagoda(c, x, base, 3, 6, RED_WALL, GREY_TILE)


def draw_tengzhou_confucius_temple(c, x, base):
    """Tengzhou Confucius Temple: chinese temple hall — columned body under a heavy
    hip roof with lifted eaves."""
    temple_hall(c, x, base, 12, RED_WALL, GREY_TILE)


def draw_tengzhou_church(c, x, base):
    """Tengzhou Church: gabled church nave with spire."""
    church(c, x, base, rgb(216, 200, 170), GREY_TILE, 12)


BESPOKE = {
    "chengtangcun": [
        ("tengzhou-museum", draw_tengzhou_museum, 20),
        ("tengzhou-olympic-center-stadium", draw_tengzhou_olympic_center_stadium, 56),
        ("tengzhou-pagoda", draw_tengzhou_pagoda, 94),
        ("tengzhou-confucius-temple", draw_tengzhou_confucius_temple, 130),
        ("tengzhou-church", draw_tengzhou_church, 162),
    ]
}
