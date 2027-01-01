"""Bespoke landmark portraits for nanyang — registered into
BESPOKE_LANDMARKS by the loader at the end of generate_capitals.py.
"""

from _ealib import (
    GREY_TILE,
    RED_WALL,
    STONE,
    TEMPLE_GREEN,
    museum_box,
    rgb,
    stadium_bowl,
    temple_hall,
    tower_block,
)


def draw_nanyang_wuhou_temple(c, x, base):
    """Nanyang Wuhou Temple: chinese temple hall — columned body under a heavy hip
    roof with lifted eaves."""
    temple_hall(c, x, base, 11, RED_WALL, TEMPLE_GREEN)


def draw_nanyang_museum(c, x, base):
    """Nanyang Museum: civic museum — bold horizontal slab, slit windows, plinth."""
    museum_box(c, x, base, 19, STONE, GREY_TILE, "curve")


def draw_nanyang_stadium(c, x, base):
    """Nanyang Stadium: modern stadium ring — concrete tiers, roof shell,
    floodlight pylons."""
    stadium_bowl(c, x, base, 26, "partial")


def draw_nanyang_confucius_temple(c, x, base):
    """Nanyang Confucius Temple: chinese temple hall — columned body under a heavy
    hip roof with lifted eaves."""
    temple_hall(c, x, base, 15, RED_WALL, GREY_TILE)


def draw_nanyang_tower(c, x, base):
    """Nanyang Tower: modern high-rise — glass curtain tower with mullion rhythm."""
    tower_block(c, x, base, 4, 14, rgb(140, 170, 200), crown="spike")


BESPOKE = {
    "nanyang": [
        ("nanyang-wuhou-temple", draw_nanyang_wuhou_temple, 20),
        ("nanyang-museum", draw_nanyang_museum, 56),
        ("nanyang-stadium", draw_nanyang_stadium, 94),
        ("nanyang-confucius-temple", draw_nanyang_confucius_temple, 130),
        ("nanyang-tower", draw_nanyang_tower, 162),
    ]
}
