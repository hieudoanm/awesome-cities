"""Bespoke landmark portraits for yancheng — registered into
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


def draw_yancheng_museum(c, x, base):
    """Yancheng Museum: civic museum — bold horizontal slab, slit windows, plinth."""
    museum_box(c, x, base, 15, STONE, GREY_TILE, "pitch")


def draw_yancheng_stadium(c, x, base):
    """Yancheng Stadium: modern stadium ring — concrete tiers, roof shell,
    floodlight pylons."""
    stadium_bowl(c, x, base, 25, "full")


def draw_yancheng_confucius_temple(c, x, base):
    """Yancheng Confucius Temple: chinese temple hall — columned body under a heavy
    hip roof with lifted eaves."""
    temple_hall(c, x, base, 13, RED_WALL, GREY_TILE)


def draw_yancheng_mosque(c, x, base):
    """Yancheng Mosque: domed mosque with twin minarets."""
    mosque(c, x, base, rgb(80, 130, 170), 14)


def draw_yancheng_christian_church(c, x, base):
    """Yancheng Christian Church: gabled church nave with spire."""
    church(c, x, base, rgb(216, 200, 170), GREY_TILE, 11)


BESPOKE = {
    "yancheng": [
        ("yancheng-museum", draw_yancheng_museum, 20),
        ("yancheng-stadium", draw_yancheng_stadium, 56),
        ("yancheng-confucius-temple", draw_yancheng_confucius_temple, 94),
        ("yancheng-mosque", draw_yancheng_mosque, 130),
        ("yancheng-christian-church", draw_yancheng_christian_church, 162),
    ]
}
