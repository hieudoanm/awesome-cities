"""Bespoke landmark portraits for handan — registered into
BESPOKE_LANDMARKS by the loader at the end of generate_capitals.py.
"""

from _ealib import (
    GREY_TILE,
    RED_WALL,
    STONE,
    TEMPLE_GREEN,
    ancient_town,
    museum_box,
    office_slab,
    rgb,
    stadium_bowl,
    temple_hall,
)


def draw_congtai_terrace(c, x, base):
    """Congtai Terrace: heritage waterside scene — whitewashed walls, dark tiled
    roofs."""
    ancient_town(c, x, base, 16)


def draw_xiangtangshan_caves(c, x, base):
    """Xiangtangshan Caves: civic slab block — regular window grid."""
    office_slab(c, x, base, 14, 8, rgb(210, 204, 194))


def draw_handan_museum(c, x, base):
    """Handan Museum: civic museum — bold horizontal slab, slit windows, plinth."""
    museum_box(c, x, base, 19, STONE, GREY_TILE, "curve")


def draw_handan_stadium(c, x, base):
    """Handan Stadium: modern stadium ring — concrete tiers, roof shell, floodlight
    pylons."""
    stadium_bowl(c, x, base, 26, "full")


def draw_handan_confucius_temple(c, x, base):
    """Handan Confucius Temple: chinese temple hall — columned body under a heavy
    hip roof with lifted eaves."""
    temple_hall(c, x, base, 15, RED_WALL, TEMPLE_GREEN)


BESPOKE = {
    "handan": [
        ("congtai-terrace", draw_congtai_terrace, 20),
        ("xiangtangshan-caves", draw_xiangtangshan_caves, 56),
        ("handan-museum", draw_handan_museum, 94),
        ("handan-stadium", draw_handan_stadium, 130),
        ("handan-confucius-temple", draw_handan_confucius_temple, 162),
    ]
}
