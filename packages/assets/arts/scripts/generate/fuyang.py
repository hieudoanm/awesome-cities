"""Bespoke landmark portraits for fuyang — registered into
BESPOKE_LANDMARKS by the loader at the end of generate_capitals.py.
"""

from _ealib import (
    GREY_TILE,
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


def draw_fuyang_museum(c, x, base):
    """Fuyang Museum: civic museum — bold horizontal slab, slit windows, plinth."""
    museum_box(c, x, base, 19, STONE, GREY_TILE, "curve")


def draw_fuyang_stadium(c, x, base):
    """Fuyang Stadium: modern stadium ring — concrete tiers, roof shell, floodlight
    pylons."""
    stadium_bowl(c, x, base, 30, "partial")


def draw_fuyang_confucius_temple(c, x, base):
    """Fuyang Confucius Temple: chinese temple hall — columned body under a heavy
    hip roof with lifted eaves."""
    temple_hall(c, x, base, 11, RED_WALL, GREY_TILE)


def draw_fuyang_mosque(c, x, base):
    """Fuyang Mosque: domed mosque with twin minarets."""
    mosque(c, x, base, TEMPLE_GREEN, 14)


def draw_fuyang_christian_church(c, x, base):
    """Fuyang Christian Church: gabled church nave with spire."""
    church(c, x, base, rgb(216, 200, 170), GREY_TILE, 11)


BESPOKE = {
    "fuyang": [
        ("fuyang-museum", draw_fuyang_museum, 20),
        ("fuyang-stadium", draw_fuyang_stadium, 56),
        ("fuyang-confucius-temple", draw_fuyang_confucius_temple, 94),
        ("fuyang-mosque", draw_fuyang_mosque, 130),
        ("fuyang-christian-church", draw_fuyang_christian_church, 162),
    ]
}
