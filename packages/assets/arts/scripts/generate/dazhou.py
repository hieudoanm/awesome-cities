"""Bespoke landmark portraits for dazhou — registered into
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


def draw_dazhou_museum(c, x, base):
    """Dazhou Museum: civic museum — bold horizontal slab, slit windows, plinth."""
    museum_box(c, x, base, 16, STONE, GREY_TILE, "curve")


def draw_dazhou_stadium(c, x, base):
    """Dazhou Stadium: modern stadium ring — concrete tiers, roof shell, floodlight
    pylons."""
    stadium_bowl(c, x, base, 31, "full")


def draw_dazhou_confucius_temple(c, x, base):
    """Dazhou Confucius Temple: chinese temple hall — columned body under a heavy
    hip roof with lifted eaves."""
    temple_hall(c, x, base, 15, RED_WALL, GREY_TILE)


def draw_dazhou_mosque(c, x, base):
    """Dazhou Mosque: domed mosque with twin minarets."""
    mosque(c, x, base, TEMPLE_GREEN, 14)


def draw_dazhou_church(c, x, base):
    """Dazhou Church: gabled church nave with spire."""
    church(c, x, base, rgb(216, 200, 170), GREY_TILE, 11)


BESPOKE = {
    "dazhou": [
        ("dazhou-museum", draw_dazhou_museum, 20),
        ("dazhou-stadium", draw_dazhou_stadium, 56),
        ("dazhou-confucius-temple", draw_dazhou_confucius_temple, 94),
        ("dazhou-mosque", draw_dazhou_mosque, 130),
        ("dazhou-church", draw_dazhou_church, 162),
    ]
}
