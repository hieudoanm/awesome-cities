"""Bespoke landmark portraits for wuzhong — registered into
BESPOKE_LANDMARKS by the loader at the end of generate_capitals.py.
"""

from _ealib import (
    GREY_TILE,
    IMPERIAL_YELLOW,
    RED_WALL,
    STONE,
    mosque,
    museum_box,
    pagoda,
    rgb,
    stadium_bowl,
    tower_block,
)


def draw_108_pagodas(c, x, base):
    """108 Pagodas: multi-eaved pagoda — stacked storeys, flying roofs, finial mast."""
    pagoda(c, x, base, 4, 7, RED_WALL, IMPERIAL_YELLOW)


def draw_wuzhong_mosque(c, x, base):
    """Wuzhong Mosque: domed mosque with twin minarets."""
    mosque(c, x, base, rgb(80, 130, 170), 14)


def draw_wuzhong_museum(c, x, base):
    """Wuzhong Museum: civic museum — bold horizontal slab, slit windows, plinth."""
    museum_box(c, x, base, 17, STONE, GREY_TILE, "flat")


def draw_wuzhong_stadium(c, x, base):
    """Wuzhong Stadium: modern stadium ring — concrete tiers, roof shell,
    floodlight pylons."""
    stadium_bowl(c, x, base, 25, "partial")


def draw_yellow_river_tower(c, x, base):
    """Yellow River Tower: modern high-rise — glass curtain tower with mullion
    rhythm."""
    tower_block(c, x, base, 4, 17, rgb(140, 170, 200), crown="spike")


BESPOKE = {
    "wuzhong": [
        ("108-pagodas", draw_108_pagodas, 20),
        ("wuzhong-mosque", draw_wuzhong_mosque, 56),
        ("wuzhong-museum", draw_wuzhong_museum, 94),
        ("wuzhong-stadium", draw_wuzhong_stadium, 130),
        ("yellow-river-tower", draw_yellow_river_tower, 162),
    ]
}
