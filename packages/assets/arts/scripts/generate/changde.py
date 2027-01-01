"""Bespoke landmark portraits for changde — registered into
BESPOKE_LANDMARKS by the loader at the end of generate_capitals.py.
"""

from _ealib import (
    GREY_TILE,
    RED_WALL,
    STONE,
    mosque,
    museum_box,
    office_slab,
    rgb,
    stadium_bowl,
    temple_hall,
)


def draw_chengtoushan(c, x, base):
    """Chengtoushan: civic slab block — regular window grid."""
    office_slab(c, x, base, 14, 8, rgb(210, 204, 194))


def draw_changde_museum(c, x, base):
    """Changde Museum: civic museum — bold horizontal slab, slit windows, plinth."""
    museum_box(c, x, base, 15, STONE, GREY_TILE, "pitch")


def draw_changde_stadium(c, x, base):
    """Changde Stadium: modern stadium ring — concrete tiers, roof shell,
    floodlight pylons."""
    stadium_bowl(c, x, base, 28, "full")


def draw_changde_confucius_temple(c, x, base):
    """Changde Confucius Temple: chinese temple hall — columned body under a heavy
    hip roof with lifted eaves."""
    temple_hall(c, x, base, 14, RED_WALL, GREY_TILE)


def draw_changde_mosque(c, x, base):
    """Changde Mosque: domed mosque with twin minarets."""
    mosque(c, x, base, rgb(80, 130, 170), 14)


BESPOKE = {
    "changde": [
        ("chengtoushan", draw_chengtoushan, 20),
        ("changde-museum", draw_changde_museum, 56),
        ("changde-stadium", draw_changde_stadium, 94),
        ("changde-confucius-temple", draw_changde_confucius_temple, 130),
        ("changde-mosque", draw_changde_mosque, 162),
    ]
}
