"""Bespoke landmark portraits for hefei — registered into
BESPOKE_LANDMARKS by the loader at the end of generate_capitals.py.
"""

from _ealib import (
    GREY_TILE,
    IMPERIAL_YELLOW,
    RED_WALL,
    monument_column,
    stadium_bowl,
    temple_hall,
    tv_tower,
)


def draw_mingjiao_temple(c, x, base):
    """Mingjiao Temple: chinese temple hall — columned body under a heavy hip roof
    with lifted eaves."""
    temple_hall(c, x, base, 13, RED_WALL, GREY_TILE)


def draw_bao_park_memorial_temple(c, x, base):
    """Bao Park Memorial Temple: chinese temple hall — columned body under a heavy
    hip roof with lifted eaves."""
    temple_hall(c, x, base, 15, RED_WALL, IMPERIAL_YELLOW)


def draw_hefei_tv_tower(c, x, base):
    """Hefei TV Tower: lattice tv tower — tapering shaft, observation pod, antenna."""
    tv_tower(c, x, base, 17, GREY_TILE)


def draw_hefei_olympic_sports_centre(c, x, base):
    """Hefei Olympic Sports Centre: modern stadium ring — concrete tiers, roof
    shell, floodlight pylons."""
    stadium_bowl(c, x, base, 24, "full")


def draw_lord_bao_statue(c, x, base):
    """Lord Bao Statue: memorial column on a stepped plinth."""
    monument_column(c, x, base, 11)


BESPOKE = {
    "hefei": [
        ("mingjiao-temple", draw_mingjiao_temple, 20),
        ("bao-park-memorial-temple", draw_bao_park_memorial_temple, 56),
        ("hefei-tv-tower", draw_hefei_tv_tower, 94),
        ("hefei-olympic-sports-centre", draw_hefei_olympic_sports_centre, 130),
        ("lord-bao-statue", draw_lord_bao_statue, 162),
    ]
}
