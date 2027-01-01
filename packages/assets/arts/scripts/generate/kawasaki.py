"""Bespoke landmark portraits for kawasaki — registered into
BESPOKE_LANDMARKS by the loader at the end of generate_capitals.py.
"""

from _ealib import (
    GREY_TILE,
    RED_WALL,
    STONE,
    TEMPLE_GREEN,
    museum_box,
    stadium_bowl,
    temple_hall,
    tv_tower,
)


def draw_kawasaki_daishi_temple(c, x, base):
    """Kawasaki Daishi Temple: chinese temple hall — columned body under a heavy
    hip roof with lifted eaves."""
    temple_hall(c, x, base, 11, RED_WALL, TEMPLE_GREEN)


def draw_fujiko_f_fujio_museum(c, x, base):
    """Fujiko F Fujio Museum: civic museum — bold horizontal slab, slit windows,
    plinth."""
    museum_box(c, x, base, 19, STONE, GREY_TILE, "curve")


def draw_todoroki_stadium(c, x, base):
    """Todoroki Stadium: modern stadium ring — concrete tiers, roof shell,
    floodlight pylons."""
    stadium_bowl(c, x, base, 30, "partial")


def draw_kawasaki_marien_tower(c, x, base):
    """Kawasaki Marien Tower: lattice tv tower — tapering shaft, observation pod,
    antenna."""
    tv_tower(c, x, base, 19, GREY_TILE)


def draw_kawasaki_shrine(c, x, base):
    """Kawasaki Shrine: chinese temple hall — columned body under a heavy hip roof
    with lifted eaves."""
    temple_hall(c, x, base, 15, RED_WALL, GREY_TILE)


BESPOKE = {
    "kawasaki": [
        ("kawasaki-daishi-temple", draw_kawasaki_daishi_temple, 20),
        ("fujiko-f-fujio-museum", draw_fujiko_f_fujio_museum, 56),
        ("todoroki-stadium", draw_todoroki_stadium, 94),
        ("kawasaki-marien-tower", draw_kawasaki_marien_tower, 130),
        ("kawasaki-shrine", draw_kawasaki_shrine, 162),
    ]
}
