"""Bespoke landmark portraits for suqian — registered into
BESPOKE_LANDMARKS by the loader at the end of generate_capitals.py.
"""

from _ealib import (
    GREY_TILE,
    RED_WALL,
    STONE,
    church,
    mosque,
    museum_box,
    rgb,
    stadium_bowl,
    temple_hall,
)


def draw_suqian_museum(c, x, base):
    """Suqian Museum: civic museum — bold horizontal slab, slit windows, plinth."""
    museum_box(c, x, base, 15, STONE, GREY_TILE, "pitch")


def draw_suqian_stadium(c, x, base):
    """Suqian Stadium: modern stadium ring — concrete tiers, roof shell, floodlight
    pylons."""
    stadium_bowl(c, x, base, 24, "partial")


def draw_suqian_confucius_temple(c, x, base):
    """Suqian Confucius Temple: chinese temple hall — columned body under a heavy
    hip roof with lifted eaves."""
    temple_hall(c, x, base, 13, RED_WALL, GREY_TILE)


def draw_suqian_mosque(c, x, base):
    """Suqian Mosque: domed mosque with twin minarets."""
    mosque(c, x, base, rgb(80, 130, 170), 14)


def draw_suqian_church(c, x, base):
    """Suqian Church: gabled church nave with spire."""
    church(c, x, base, rgb(216, 200, 170), GREY_TILE, 11)


BESPOKE = {
    "suqian": [
        ("suqian-museum", draw_suqian_museum, 20),
        ("suqian-stadium", draw_suqian_stadium, 56),
        ("suqian-confucius-temple", draw_suqian_confucius_temple, 94),
        ("suqian-mosque", draw_suqian_mosque, 130),
        ("suqian-church", draw_suqian_church, 162),
    ]
}
