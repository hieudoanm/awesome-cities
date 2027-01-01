"""Bespoke landmark portraits for mianyang — registered into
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
    stadium_bowl,
    temple_hall,
)


def draw_yuquan_temple(c, x, base):
    """Yuquan Temple: chinese temple hall — columned body under a heavy hip roof
    with lifted eaves."""
    temple_hall(c, x, base, 13, RED_WALL, IMPERIAL_YELLOW)


def draw_beichuan_earthquake_museum(c, x, base):
    """Beichuan Earthquake Museum: civic museum — bold horizontal slab, slit
    windows, plinth."""
    museum_box(c, x, base, 14, STONE, GREY_TILE, "flat")


def draw_mianyang_museum(c, x, base):
    """Mianyang Museum: civic museum — bold horizontal slab, slit windows, plinth."""
    museum_box(c, x, base, 18, STONE, GREY_TILE, "pitch")


def draw_mianyang_stadium(c, x, base):
    """Mianyang Stadium: modern stadium ring — concrete tiers, roof shell,
    floodlight pylons."""
    stadium_bowl(c, x, base, 28, "partial")


def draw_mianyang_mosque(c, x, base):
    """Mianyang Mosque: domed mosque with twin minarets."""
    mosque(c, x, base, TEMPLE_GREEN, 14)


BESPOKE = {
    "mianyang": [
        ("yuquan-temple", draw_yuquan_temple, 20),
        ("beichuan-earthquake-museum", draw_beichuan_earthquake_museum, 56),
        ("mianyang-museum", draw_mianyang_museum, 94),
        ("mianyang-stadium", draw_mianyang_stadium, 130),
        ("mianyang-mosque", draw_mianyang_mosque, 162),
    ]
}
