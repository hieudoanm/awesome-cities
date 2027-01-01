"""Bespoke landmark portraits for luoyang — registered into
BESPOKE_LANDMARKS by the loader at the end of generate_capitals.py.
"""

from _ealib import (
    GREY_TILE,
    RED_WALL,
    STONE,
    TEMPLE_GREEN,
    cliff_buddha,
    museum_box,
    pagoda,
    stadium_bowl,
    temple_hall,
)


def draw_longmen_grottoes_buddha(c, x, base):
    """Longmen Grottoes Buddha: the vairocana of fengxian temple — the great serene
    face carved into the limestone cliff by the Yi river."""
    cliff_buddha(c, x, base, 16)


def draw_white_horse_temple(c, x, base):
    """White Horse Temple: china's first buddhist temple — red gate wall with the
    pair of stone horses, qiyun pagoda beyond."""
    temple_hall(c, x - 2, base, 9, RED_WALL, GREY_TILE)
    pagoda(c, x + 7, base, 3, 4, RED_WALL, GREY_TILE)


def draw_luoyang_museum(c, x, base):
    """Luoyang Museum: civic museum — bold horizontal slab, slit windows, plinth."""
    museum_box(c, x, base, 19, STONE, GREY_TILE, "curve")


def draw_guanlin_temple(c, x, base):
    """Guanlin Temple: chinese temple hall — columned body under a heavy hip roof
    with lifted eaves."""
    temple_hall(c, x, base, 15, RED_WALL, TEMPLE_GREEN)


def draw_luoyang_stadium(c, x, base):
    """Luoyang Stadium: modern stadium ring — concrete tiers, roof shell,
    floodlight pylons."""
    stadium_bowl(c, x, base, 25, "full")


BESPOKE = {
    "luoyang": [
        ("longmen-grottoes-buddha", draw_longmen_grottoes_buddha, 20),
        ("white-horse-temple", draw_white_horse_temple, 56),
        ("luoyang-museum", draw_luoyang_museum, 94),
        ("guanlin-temple", draw_guanlin_temple, 130),
        ("luoyang-stadium", draw_luoyang_stadium, 162),
    ]
}
