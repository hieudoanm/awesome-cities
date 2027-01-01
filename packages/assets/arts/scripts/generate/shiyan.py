"""Bespoke landmark portraits for shiyan — registered into
BESPOKE_LANDMARKS by the loader at the end of generate_capitals.py.
"""

from _ealib import (
    GREY_TILE,
    IMPERIAL_YELLOW,
    RED_WALL,
    STONE,
    museum_box,
    office_slab,
    rgb,
    stadium_bowl,
    temple_hall,
)


def draw_wudang_golden_hall(c, x, base):
    """Wudang Golden Hall: civic slab block — regular window grid."""
    office_slab(c, x, base, 14, 8, rgb(210, 204, 194))


def draw_zixiao_temple(c, x, base):
    """Zixiao Temple: chinese temple hall — columned body under a heavy hip roof
    with lifted eaves."""
    temple_hall(c, x, base, 13, RED_WALL, GREY_TILE)


def draw_shiyan_museum(c, x, base):
    """Shiyan Museum: civic museum — bold horizontal slab, slit windows, plinth."""
    museum_box(c, x, base, 14, STONE, GREY_TILE, "flat")


def draw_shiyan_sports_center_stadium(c, x, base):
    """Shiyan Sports Center Stadium: modern stadium ring — concrete tiers, roof
    shell, floodlight pylons."""
    stadium_bowl(c, x, base, 24, "partial")


def draw_nanyan_temple(c, x, base):
    """Nanyan Temple: chinese temple hall — columned body under a heavy hip roof
    with lifted eaves."""
    temple_hall(c, x, base, 15, RED_WALL, IMPERIAL_YELLOW)


BESPOKE = {
    "shiyan": [
        ("wudang-golden-hall", draw_wudang_golden_hall, 20),
        ("zixiao-temple", draw_zixiao_temple, 56),
        ("shiyan-museum", draw_shiyan_museum, 94),
        ("shiyan-sports-center-stadium", draw_shiyan_sports_center_stadium, 130),
        ("nanyan-temple", draw_nanyan_temple, 162),
    ]
}
