"""Bespoke landmark portraits for jinjiang — registered into
BESPOKE_LANDMARKS by the loader at the end of generate_capitals.py.
"""

from _ealib import (
    GREY_TILE,
    IMPERIAL_YELLOW,
    RED_WALL,
    STONE,
    church,
    mosque,
    museum_box,
    rgb,
    stadium_bowl,
    temple_hall,
)


def draw_jinjiang_museum(c, x, base):
    """Jinjiang Museum: civic museum — bold horizontal slab, slit windows, plinth."""
    museum_box(c, x, base, 17, STONE, GREY_TILE, "flat")


def draw_jinjiang_stadium(c, x, base):
    """Jinjiang Stadium: modern stadium ring — concrete tiers, roof shell,
    floodlight pylons."""
    stadium_bowl(c, x, base, 30, "full")


def draw_jinjiang_confucius_temple(c, x, base):
    """Jinjiang Confucius Temple: chinese temple hall — columned body under a heavy
    hip roof with lifted eaves."""
    temple_hall(c, x, base, 15, RED_WALL, IMPERIAL_YELLOW)


def draw_jinjiang_mosque(c, x, base):
    """Jinjiang Mosque: domed mosque with twin minarets."""
    mosque(c, x, base, rgb(80, 130, 170), 14)


def draw_jinjiang_church(c, x, base):
    """Jinjiang Church: gabled church nave with spire."""
    church(c, x, base, rgb(216, 200, 170), GREY_TILE, 10)


BESPOKE = {
    "jinjiang": [
        ("jinjiang-museum", draw_jinjiang_museum, 20),
        ("jinjiang-stadium", draw_jinjiang_stadium, 56),
        ("jinjiang-confucius-temple", draw_jinjiang_confucius_temple, 94),
        ("jinjiang-mosque", draw_jinjiang_mosque, 130),
        ("jinjiang-church", draw_jinjiang_church, 162),
    ]
}
