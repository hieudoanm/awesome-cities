"""Bespoke landmark portraits for heze — registered into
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


def draw_heze_museum(c, x, base):
    """Heze Museum: civic museum — bold horizontal slab, slit windows, plinth."""
    museum_box(c, x, base, 17, STONE, GREY_TILE, "flat")


def draw_heze_stadium(c, x, base):
    """Heze Stadium: modern stadium ring — concrete tiers, roof shell, floodlight
    pylons."""
    stadium_bowl(c, x, base, 30, "partial")


def draw_heze_confucius_temple(c, x, base):
    """Heze Confucius Temple: chinese temple hall — columned body under a heavy hip
    roof with lifted eaves."""
    temple_hall(c, x, base, 15, RED_WALL, GREY_TILE)


def draw_heze_mosque(c, x, base):
    """Heze Mosque: domed mosque with twin minarets."""
    mosque(c, x, base, TEMPLE_GREEN, 14)


def draw_heze_church(c, x, base):
    """Heze Church: gabled church nave with spire."""
    church(c, x, base, rgb(216, 200, 170), GREY_TILE, 13)


BESPOKE = {
    "heze": [
        ("heze-museum", draw_heze_museum, 20),
        ("heze-stadium", draw_heze_stadium, 56),
        ("heze-confucius-temple", draw_heze_confucius_temple, 94),
        ("heze-mosque", draw_heze_mosque, 130),
        ("heze-church", draw_heze_church, 162),
    ]
}
