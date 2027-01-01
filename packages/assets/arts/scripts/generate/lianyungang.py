"""Bespoke landmark portraits for lianyungang — registered into
BESPOKE_LANDMARKS by the loader at the end of generate_capitals.py.
"""

from _ealib import (
    GREY_TILE,
    RED_WALL,
    STONE,
    TEMPLE_GREEN,
    museum_box,
    rgb,
    stadium_bowl,
    temple_hall,
    tower_block,
)


def draw_huaguo_mountain_temple(c, x, base):
    """Huaguo Mountain Temple: chinese temple hall — columned body under a heavy
    hip roof with lifted eaves."""
    temple_hall(c, x, base, 11, RED_WALL, TEMPLE_GREEN)


def draw_lianyungang_museum(c, x, base):
    """Lianyungang Museum: civic museum — bold horizontal slab, slit windows, plinth."""
    museum_box(c, x, base, 16, STONE, GREY_TILE, "curve")


def draw_lianyungang_sports_center_stadium(c, x, base):
    """Lianyungang Sports Center Stadium: modern stadium ring — concrete tiers,
    roof shell, floodlight pylons."""
    stadium_bowl(c, x, base, 27, "partial")


def draw_haiwei_temple(c, x, base):
    """Haiwei Temple: chinese temple hall — columned body under a heavy hip roof
    with lifted eaves."""
    temple_hall(c, x, base, 14, RED_WALL, GREY_TILE)


def draw_lianyungang_tower(c, x, base):
    """Lianyungang Tower: modern high-rise — glass curtain tower with mullion rhythm."""
    tower_block(c, x, base, 4, 14, rgb(140, 170, 200), crown="spike")


BESPOKE = {
    "lianyungang": [
        ("huaguo-mountain-temple", draw_huaguo_mountain_temple, 20),
        ("lianyungang-museum", draw_lianyungang_museum, 56),
        (
            "lianyungang-sports-center-stadium",
            draw_lianyungang_sports_center_stadium,
            94,
        ),
        ("haiwei-temple", draw_haiwei_temple, 130),
        ("lianyungang-tower", draw_lianyungang_tower, 162),
    ]
}
