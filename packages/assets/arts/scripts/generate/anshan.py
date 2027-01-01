"""Bespoke landmark portraits for anshan — registered into
BESPOKE_LANDMARKS by the loader at the end of generate_capitals.py.
"""

from _ealib import (
    GREY_TILE,
    RED_WALL,
    STONE,
    TEMPLE_GREEN,
    cliff_buddha,
    museum_box,
    stadium_bowl,
    temple_hall,
)


def draw_jade_buddha_garden(c, x, base):
    """Jade Buddha Garden: giant buddha carved into the cliff — niche and seated
    figure."""
    cliff_buddha(c, x, base, 16)


def draw_qianshan_temple(c, x, base):
    """Qianshan Temple: chinese temple hall — columned body under a heavy hip roof
    with lifted eaves."""
    temple_hall(c, x, base, 12, RED_WALL, TEMPLE_GREEN)


def draw_anshan_stadium(c, x, base):
    """Anshan Stadium: modern stadium ring — concrete tiers, roof shell, floodlight
    pylons."""
    stadium_bowl(c, x, base, 30, "full")


def draw_anshan_museum(c, x, base):
    """Anshan Museum: civic museum — bold horizontal slab, slit windows, plinth."""
    museum_box(c, x, base, 15, STONE, GREY_TILE, "pitch")


def draw_yufoshan_temple(c, x, base):
    """Yufoshan Temple: chinese temple hall — columned body under a heavy hip roof
    with lifted eaves."""
    temple_hall(c, x, base, 14, RED_WALL, GREY_TILE)


BESPOKE = {
    "anshan": [
        ("jade-buddha-garden", draw_jade_buddha_garden, 20),
        ("qianshan-temple", draw_qianshan_temple, 56),
        ("anshan-stadium", draw_anshan_stadium, 94),
        ("anshan-museum", draw_anshan_museum, 130),
        ("yufoshan-temple", draw_yufoshan_temple, 162),
    ]
}
