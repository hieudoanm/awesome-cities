"""Bespoke landmark portraits for liuzhou — registered into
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
)


def draw_liuzhou_museum(c, x, base):
    """Liuzhou Museum: civic museum — bold horizontal slab, slit windows, plinth."""
    museum_box(c, x, base, 19, STONE, GREY_TILE, "curve")


def draw_yufeng_mountain_temple(c, x, base):
    """Yufeng Mountain Temple: chinese temple hall — columned body under a heavy
    hip roof with lifted eaves."""
    temple_hall(c, x, base, 15, RED_WALL, GREY_TILE)


def draw_liuzhou_sports_center_stadium(c, x, base):
    """Liuzhou Sports Center Stadium: modern stadium ring — concrete tiers, roof
    shell, floodlight pylons."""
    stadium_bowl(c, x, base, 27, "partial")


def draw_liuzhou_confucius_temple(c, x, base):
    """Liuzhou Confucius Temple: chinese temple hall — columned body under a heavy
    hip roof with lifted eaves."""
    temple_hall(c, x, base, 13, RED_WALL, TEMPLE_GREEN)


def draw_xilai_temple(c, x, base):
    """Xilai Temple: chinese temple hall — columned body under a heavy hip roof
    with lifted eaves."""
    temple_hall(c, x, base, 11, RED_WALL, TEMPLE_GREEN)


BESPOKE = {
    "liuzhou": [
        ("liuzhou-museum", draw_liuzhou_museum, 20),
        ("yufeng-mountain-temple", draw_yufeng_mountain_temple, 56),
        ("liuzhou-sports-center-stadium", draw_liuzhou_sports_center_stadium, 94),
        ("liuzhou-confucius-temple", draw_liuzhou_confucius_temple, 130),
        ("xilai-temple", draw_xilai_temple, 162),
    ]
}
