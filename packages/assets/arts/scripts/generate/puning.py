"""Bespoke landmark portraits for puning — registered into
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


def draw_puning_museum(c, x, base):
    """Puning Museum: civic museum — bold horizontal slab, slit windows, plinth."""
    museum_box(c, x, base, 19, STONE, GREY_TILE, "curve")


def draw_puning_stadium(c, x, base):
    """Puning Stadium: modern stadium ring — concrete tiers, roof shell, floodlight
    pylons."""
    stadium_bowl(c, x, base, 26, "partial")


def draw_puning_confucius_temple(c, x, base):
    """Puning Confucius Temple: chinese temple hall — columned body under a heavy
    hip roof with lifted eaves."""
    temple_hall(c, x, base, 11, RED_WALL, TEMPLE_GREEN)


def draw_puning_mosque(c, x, base):
    """Puning Mosque: domed mosque with twin minarets."""
    mosque(c, x, base, rgb(80, 130, 170), 14)


def draw_puning_church(c, x, base):
    """Puning Church: gabled church nave with spire."""
    church(c, x, base, rgb(216, 200, 170), GREY_TILE, 13)


BESPOKE = {
    "puning": [
        ("puning-museum", draw_puning_museum, 20),
        ("puning-stadium", draw_puning_stadium, 56),
        ("puning-confucius-temple", draw_puning_confucius_temple, 94),
        ("puning-mosque", draw_puning_mosque, 130),
        ("puning-church", draw_puning_church, 162),
    ]
}
