"""Bespoke landmark portraits for xinyang — registered into
BESPOKE_LANDMARKS by the loader at the end of generate_capitals.py.
"""

from _ealib import (
    GREY_TILE,
    IMPERIAL_YELLOW,
    RED_WALL,
    STONE,
    TEMPLE_GREEN,
    mosque,
    museum_box,
    office_slab,
    rgb,
    stadium_bowl,
    temple_hall,
)


def draw_xiahewan_iron_works_site(c, x, base):
    """Xiahewan Iron Works Site: civic slab block — regular window grid."""
    office_slab(c, x, base, 14, 8, rgb(210, 204, 194))


def draw_xinyang_museum(c, x, base):
    """Xinyang Museum: civic museum — bold horizontal slab, slit windows, plinth."""
    museum_box(c, x, base, 15, STONE, GREY_TILE, "pitch")


def draw_xinyang_stadium(c, x, base):
    """Xinyang Stadium: modern stadium ring — concrete tiers, roof shell,
    floodlight pylons."""
    stadium_bowl(c, x, base, 27, "full")


def draw_xinyang_confucius_temple(c, x, base):
    """Xinyang Confucius Temple: chinese temple hall — columned body under a heavy
    hip roof with lifted eaves."""
    temple_hall(c, x, base, 15, RED_WALL, IMPERIAL_YELLOW)


def draw_xinyang_mosque(c, x, base):
    """Xinyang Mosque: domed mosque with twin minarets."""
    mosque(c, x, base, TEMPLE_GREEN, 14)


BESPOKE = {
    "xinyang": [
        ("xiahewan-iron-works-site", draw_xiahewan_iron_works_site, 20),
        ("xinyang-museum", draw_xinyang_museum, 56),
        ("xinyang-stadium", draw_xinyang_stadium, 94),
        ("xinyang-confucius-temple", draw_xinyang_confucius_temple, 130),
        ("xinyang-mosque", draw_xinyang_mosque, 162),
    ]
}
