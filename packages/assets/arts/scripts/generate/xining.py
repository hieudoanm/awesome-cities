"""Bespoke landmark portraits for xining — registered into
BESPOKE_LANDMARKS by the loader at the end of generate_capitals.py.
"""

from _ealib import (
    GREY_TILE,
    RED_WALL,
    TEMPLE_GREEN,
    mosque,
    stadium_bowl,
    temple_hall,
    tv_tower,
)


def draw_dongguan_mosque_xining(c, x, base):
    """Dongguan Mosque Xining: domed mosque with twin minarets."""
    mosque(c, x, base, TEMPLE_GREEN, 14)


def draw_ta_er_monastery(c, x, base):
    """Ta'er Monastery: chinese temple hall — columned body under a heavy hip roof
    with lifted eaves."""
    temple_hall(c, x, base, 12, RED_WALL, TEMPLE_GREEN)


def draw_north_mountain_temple_xining(c, x, base):
    """North Mountain Temple Xining: chinese temple hall — columned body under a
    heavy hip roof with lifted eaves."""
    temple_hall(c, x, base, 13, RED_WALL, GREY_TILE)


def draw_xining_tv_tower(c, x, base):
    """Xining TV Tower: lattice tv tower — tapering shaft, observation pod, antenna."""
    tv_tower(c, x, base, 19, GREY_TILE)


def draw_xining_stadium(c, x, base):
    """Xining Stadium: modern stadium ring — concrete tiers, roof shell, floodlight
    pylons."""
    stadium_bowl(c, x, base, 30, "full")


BESPOKE = {
    "xining": [
        ("dongguan-mosque-xining", draw_dongguan_mosque_xining, 20),
        ("ta-er-monastery", draw_ta_er_monastery, 56),
        ("north-mountain-temple-xining", draw_north_mountain_temple_xining, 94),
        ("xining-tv-tower", draw_xining_tv_tower, 130),
        ("xining-stadium", draw_xining_stadium, 162),
    ]
}
