"""Bespoke landmark portraits for jinhua — registered into
BESPOKE_LANDMARKS by the loader at the end of generate_capitals.py.
"""

from _ealib import (
    GREY_TILE,
    IMPERIAL_YELLOW,
    RED_WALL,
    STONE,
    museum_box,
    rgb,
    stadium_bowl,
    temple_hall,
    tower_block,
)


def draw_bayong_tower(c, x, base):
    """Bayong Tower: modern high-rise — glass curtain tower with mullion rhythm."""
    tower_block(c, x, base, 6, 16, rgb(140, 170, 200), crown="spike")


def draw_jinhua_museum(c, x, base):
    """Jinhua Museum: civic museum — bold horizontal slab, slit windows, plinth."""
    museum_box(c, x, base, 17, STONE, GREY_TILE, "flat")


def draw_jinhua_stadium(c, x, base):
    """Jinhua Stadium: modern stadium ring — concrete tiers, roof shell, floodlight
    pylons."""
    stadium_bowl(c, x, base, 25, "partial")


def draw_jinhua_confucius_temple(c, x, base):
    """Jinhua Confucius Temple: chinese temple hall — columned body under a heavy
    hip roof with lifted eaves."""
    temple_hall(c, x, base, 14, RED_WALL, GREY_TILE)


def draw_taiping_tianguo_palace(c, x, base):
    """Taiping Tianguo Palace: palace hall — imperial yellow roofs over red columns."""
    temple_hall(c, x, base, 15, RED_WALL, IMPERIAL_YELLOW, roof_rise=4)


BESPOKE = {
    "jinhua": [
        ("bayong-tower", draw_bayong_tower, 20),
        ("jinhua-museum", draw_jinhua_museum, 56),
        ("jinhua-stadium", draw_jinhua_stadium, 94),
        ("jinhua-confucius-temple", draw_jinhua_confucius_temple, 130),
        ("taiping-tianguo-palace", draw_taiping_tianguo_palace, 162),
    ]
}
