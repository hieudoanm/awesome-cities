"""Bespoke landmark portraits for baoshan — registered into
BESPOKE_LANDMARKS by the loader at the end of generate_capitals.py.
"""

from _ealib import (
    GREY_TILE,
    IMPERIAL_YELLOW,
    RED_WALL,
    STONE,
    church,
    city_wall,
    museum_box,
    rgb,
    stadium_bowl,
    temple_hall,
)


def draw_wusong_fort_baoshan(c, x, base):
    """Wusong Fort Baoshan: fortification — heavy crenellated rampart with gate."""
    city_wall(c, x, base, 15, 7)


def draw_baoshan_museum(c, x, base):
    """Baoshan Museum: civic museum — bold horizontal slab, slit windows, plinth."""
    museum_box(c, x, base, 14, STONE, GREY_TILE, "flat")


def draw_baoshan_stadium(c, x, base):
    """Baoshan Stadium: modern stadium ring — concrete tiers, roof shell,
    floodlight pylons."""
    stadium_bowl(c, x, base, 29, "full")


def draw_baoshan_temple(c, x, base):
    """Baoshan Temple: chinese temple hall — columned body under a heavy hip roof
    with lifted eaves."""
    temple_hall(c, x, base, 11, RED_WALL, IMPERIAL_YELLOW)


def draw_baoshan_church(c, x, base):
    """Baoshan Church: gabled church nave with spire."""
    church(c, x, base, rgb(216, 200, 170), GREY_TILE, 13)


BESPOKE = {
    "baoshan": [
        ("wusong-fort-baoshan", draw_wusong_fort_baoshan, 20),
        ("baoshan-museum", draw_baoshan_museum, 56),
        ("baoshan-stadium", draw_baoshan_stadium, 94),
        ("baoshan-temple", draw_baoshan_temple, 130),
        ("baoshan-church", draw_baoshan_church, 162),
    ]
}
