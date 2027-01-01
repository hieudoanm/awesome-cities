"""Bespoke landmark portraits for lianjiang — registered into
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


def draw_lianjiang_museum(c, x, base):
    """Lianjiang Museum: civic museum — bold horizontal slab, slit windows, plinth."""
    museum_box(c, x, base, 19, STONE, GREY_TILE, "curve")


def draw_lianjiang_stadium(c, x, base):
    """Lianjiang Stadium: modern stadium ring — concrete tiers, roof shell,
    floodlight pylons."""
    stadium_bowl(c, x, base, 27, "full")


def draw_lianjiang_confucius_temple(c, x, base):
    """Lianjiang Confucius Temple: chinese temple hall — columned body under a
    heavy hip roof with lifted eaves."""
    temple_hall(c, x, base, 14, RED_WALL, GREY_TILE)


def draw_lianjiang_mosque(c, x, base):
    """Lianjiang Mosque: domed mosque with twin minarets."""
    mosque(c, x, base, rgb(80, 130, 170), 14)


def draw_lianjiang_church(c, x, base):
    """Lianjiang Church: gabled church nave with spire."""
    church(c, x, base, rgb(216, 200, 170), GREY_TILE, 13)


BESPOKE = {
    "lianjiang": [
        ("lianjiang-museum", draw_lianjiang_museum, 20),
        ("lianjiang-stadium", draw_lianjiang_stadium, 56),
        ("lianjiang-confucius-temple", draw_lianjiang_confucius_temple, 94),
        ("lianjiang-mosque", draw_lianjiang_mosque, 130),
        ("lianjiang-church", draw_lianjiang_church, 162),
    ]
}
