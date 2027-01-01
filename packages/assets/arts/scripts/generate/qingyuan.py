"""Bespoke landmark portraits for qingyuan — registered into
BESPOKE_LANDMARKS by the loader at the end of generate_capitals.py.
"""

from _ealib import (
    GREY_TILE,
    RED_WALL,
    STONE,
    TEMPLE_GREEN,
    city_wall,
    mosque,
    museum_box,
    stadium_bowl,
    temple_hall,
)


def draw_feilai_temple_qingyuan(c, x, base):
    """Feilai Temple (Qingyuan): chinese temple hall — columned body under a heavy
    hip roof with lifted eaves."""
    temple_hall(c, x, base, 13, RED_WALL, TEMPLE_GREEN)


def draw_qingyuan_city_wall(c, x, base):
    """Qingyuan City Wall: crenellated city wall section with arched gate tower."""
    city_wall(c, x, base, 15)


def draw_qingyuan_museum(c, x, base):
    """Qingyuan Museum: civic museum — bold horizontal slab, slit windows, plinth."""
    museum_box(c, x, base, 16, STONE, GREY_TILE, "curve")


def draw_qingyuan_stadium(c, x, base):
    """Qingyuan Stadium: modern stadium ring — concrete tiers, roof shell,
    floodlight pylons."""
    stadium_bowl(c, x, base, 28, "partial")


def draw_qingyuan_mosque(c, x, base):
    """Qingyuan Mosque: domed mosque with twin minarets."""
    mosque(c, x, base, TEMPLE_GREEN, 14)


BESPOKE = {
    "qingyuan": [
        ("feilai-temple-qingyuan", draw_feilai_temple_qingyuan, 20),
        ("qingyuan-city-wall", draw_qingyuan_city_wall, 56),
        ("qingyuan-museum", draw_qingyuan_museum, 94),
        ("qingyuan-stadium", draw_qingyuan_stadium, 130),
        ("qingyuan-mosque", draw_qingyuan_mosque, 162),
    ]
}
