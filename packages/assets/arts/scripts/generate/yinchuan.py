"""Bespoke landmark portraits for yinchuan — registered into
BESPOKE_LANDMARKS by the loader at the end of generate_capitals.py.
"""

from _ealib import (
    RED_WALL,
    RUST_TILE,
    TEMPLE_GREEN,
    gate_tower,
    mosque,
    pagoda,
    stadium_bowl,
)


def draw_western_xia_mausoleum_pagoda(c, x, base):
    """Western Xia Mausoleum Pagoda: multi-eaved pagoda — stacked storeys, flying
    roofs, finial mast."""
    pagoda(c, x, base, 6, 7, RED_WALL, RUST_TILE)


def draw_haibao_pagoda_temple(c, x, base):
    """Haibao Pagoda Temple: multi-eaved pagoda — stacked storeys, flying roofs,
    finial mast."""
    pagoda(c, x, base, 5, 9, RED_WALL, TEMPLE_GREEN)


def draw_yinchuan_mosque(c, x, base):
    """Yinchuan Mosque: domed mosque with twin minarets."""
    mosque(c, x, base, TEMPLE_GREEN, 14)


def draw_yinchuan_stadium(c, x, base):
    """Yinchuan Stadium: modern stadium ring — concrete tiers, roof shell,
    floodlight pylons."""
    stadium_bowl(c, x, base, 31, "full")


def draw_drum_tower_yinchuan(c, x, base):
    """Drum Tower Yinchuan: multi-tier tower on an arched brick base."""
    gate_tower(c, x, base, 9, 2)


BESPOKE = {
    "yinchuan": [
        ("western-xia-mausoleum-pagoda", draw_western_xia_mausoleum_pagoda, 20),
        ("haibao-pagoda-temple", draw_haibao_pagoda_temple, 56),
        ("yinchuan-mosque", draw_yinchuan_mosque, 94),
        ("yinchuan-stadium", draw_yinchuan_stadium, 130),
        ("drum-tower-yinchuan", draw_drum_tower_yinchuan, 162),
    ]
}
