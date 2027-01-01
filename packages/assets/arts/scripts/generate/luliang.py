"""Bespoke landmark portraits for luliang — registered into
BESPOKE_LANDMARKS by the loader at the end of generate_capitals.py.
"""

from _ealib import (
    GREY_TILE,
    IMPERIAL_YELLOW,
    RED_WALL,
    STONE,
    TEMPLE_GREEN,
    church,
    mosque,
    museum_box,
    rgb,
    stadium_bowl,
    temple_hall,
)


def draw_luliang_museum(c, x, base):
    """Luliang Museum: civic museum — bold horizontal slab, slit windows, plinth."""
    museum_box(c, x, base, 14, STONE, GREY_TILE, "flat")


def draw_luliang_stadium(c, x, base):
    """Luliang Stadium: modern stadium ring — concrete tiers, roof shell,
    floodlight pylons."""
    stadium_bowl(c, x, base, 27, "partial")


def draw_luliang_confucius_temple(c, x, base):
    """Luliang Confucius Temple: chinese temple hall — columned body under a heavy
    hip roof with lifted eaves."""
    temple_hall(c, x, base, 15, RED_WALL, IMPERIAL_YELLOW)


def draw_luliang_mosque(c, x, base):
    """Luliang Mosque: domed mosque with twin minarets."""
    mosque(c, x, base, TEMPLE_GREEN, 14)


def draw_luliang_church(c, x, base):
    """Luliang Church: gabled church nave with spire."""
    church(c, x, base, rgb(216, 200, 170), GREY_TILE, 12)


BESPOKE = {
    "luliang": [
        ("luliang-museum", draw_luliang_museum, 20),
        ("luliang-stadium", draw_luliang_stadium, 56),
        ("luliang-confucius-temple", draw_luliang_confucius_temple, 94),
        ("luliang-mosque", draw_luliang_mosque, 130),
        ("luliang-church", draw_luliang_church, 162),
    ]
}
