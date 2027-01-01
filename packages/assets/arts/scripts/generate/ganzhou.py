"""Bespoke landmark portraits for ganzhou — registered into
BESPOKE_LANDMARKS by the loader at the end of generate_capitals.py.
"""

from _ealib import (
    GREY_TILE,
    IMPERIAL_YELLOW,
    RED_WALL,
    STONE,
    cable_bridge,
    museum_box,
    pagoda,
    stadium_bowl,
    temple_hall,
)


def draw_yugutai_pavilion(c, x, base):
    """Yugutai Pavilion: open pavilion form — compact columned hall under a tiled
    hip roof."""
    temple_hall(c, x, base, 7, RED_WALL, GREY_TILE, roof_rise=2)


def draw_ganzhou_pontoon_bridge(c, x, base):
    """Ganzhou Pontoon Bridge: modern cable-stayed bridge — towers, fan cables, low
    deck."""
    cable_bridge(c, x, base, 26, 12)


def draw_ganzhou_museum(c, x, base):
    """Ganzhou Museum: civic museum — bold horizontal slab, slit windows, plinth."""
    museum_box(c, x, base, 16, STONE, GREY_TILE, "curve")


def draw_ganzhou_sports_center_stadium(c, x, base):
    """Ganzhou Sports Center Stadium: modern stadium ring — concrete tiers, roof
    shell, floodlight pylons."""
    stadium_bowl(c, x, base, 26, "partial")


def draw_bajingtai_pagoda(c, x, base):
    """Bajingtai Pagoda: multi-eaved pagoda — stacked storeys, flying roofs, finial
    mast."""
    pagoda(c, x, base, 3, 7, RED_WALL, IMPERIAL_YELLOW)


BESPOKE = {
    "ganzhou": [
        ("yugutai-pavilion", draw_yugutai_pavilion, 20),
        ("ganzhou-pontoon-bridge", draw_ganzhou_pontoon_bridge, 56),
        ("ganzhou-museum", draw_ganzhou_museum, 94),
        ("ganzhou-sports-center-stadium", draw_ganzhou_sports_center_stadium, 130),
        ("bajingtai-pagoda", draw_bajingtai_pagoda, 162),
    ]
}
