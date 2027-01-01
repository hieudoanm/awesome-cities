"""Bespoke landmark portraits for shijiazhuang — registered into
BESPOKE_LANDMARKS by the loader at the end of generate_capitals.py.
"""

from _ealib import (
    GREY_TILE,
    RED_WALL,
    STONE,
    TEMPLE_GREEN,
    cable_bridge,
    museum_box,
    pagoda,
    stadium_bowl,
    temple_hall,
)


def draw_zhaozhou_bridge_museum(c, x, base):
    """Zhaozhou Bridge Museum: modern cable-stayed bridge — towers, fan cables, low
    deck."""
    cable_bridge(c, x, base, 26, 12)


def draw_xumi_pagoda_zhengding(c, x, base):
    """Xumi Pagoda Zhengding: multi-eaved pagoda — stacked storeys, flying roofs,
    finial mast."""
    pagoda(c, x, base, 4, 9, RED_WALL, TEMPLE_GREEN)


def draw_longxing_temple(c, x, base):
    """Longxing Temple: chinese temple hall — columned body under a heavy hip roof
    with lifted eaves."""
    temple_hall(c, x, base, 11, RED_WALL, TEMPLE_GREEN)


def draw_shijiazhuang_stadium(c, x, base):
    """Shijiazhuang Stadium: modern stadium ring — concrete tiers, roof shell,
    floodlight pylons."""
    stadium_bowl(c, x, base, 29, "full")


def draw_hebei_museum(c, x, base):
    """Hebei Museum: civic museum — bold horizontal slab, slit windows, plinth."""
    museum_box(c, x, base, 18, STONE, GREY_TILE, "pitch")


BESPOKE = {
    "shijiazhuang": [
        ("zhaozhou-bridge-museum", draw_zhaozhou_bridge_museum, 20),
        ("xumi-pagoda-zhengding", draw_xumi_pagoda_zhengding, 56),
        ("longxing-temple", draw_longxing_temple, 94),
        ("shijiazhuang-stadium", draw_shijiazhuang_stadium, 130),
        ("hebei-museum", draw_hebei_museum, 162),
    ]
}
