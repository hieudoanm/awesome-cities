"""Bespoke landmark portraits for yunfu — registered into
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


def draw_yunfu_museum(c, x, base):
    """Yunfu Museum: civic museum — bold horizontal slab, slit windows, plinth."""
    museum_box(c, x, base, 15, STONE, GREY_TILE, "pitch")


def draw_yunfu_stadium(c, x, base):
    """Yunfu Stadium: modern stadium ring — concrete tiers, roof shell, floodlight
    pylons."""
    stadium_bowl(c, x, base, 25, "full")


def draw_yunfu_confucius_temple(c, x, base):
    """Yunfu Confucius Temple: chinese temple hall — columned body under a heavy
    hip roof with lifted eaves."""
    temple_hall(c, x, base, 12, RED_WALL, GREY_TILE)


def draw_yunfu_mosque(c, x, base):
    """Yunfu Mosque: domed mosque with twin minarets."""
    mosque(c, x, base, TEMPLE_GREEN, 14)


def draw_yunfu_church(c, x, base):
    """Yunfu Church: gabled church nave with spire."""
    church(c, x, base, rgb(216, 200, 170), GREY_TILE, 10)


BESPOKE = {
    "yunfu": [
        ("yunfu-museum", draw_yunfu_museum, 20),
        ("yunfu-stadium", draw_yunfu_stadium, 56),
        ("yunfu-confucius-temple", draw_yunfu_confucius_temple, 94),
        ("yunfu-mosque", draw_yunfu_mosque, 130),
        ("yunfu-church", draw_yunfu_church, 162),
    ]
}
