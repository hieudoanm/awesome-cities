"""Bespoke landmark portraits for dalian — registered into
BESPOKE_LANDMARKS by the loader at the end of generate_capitals.py.
"""

from _ealib import (
    GREY_TILE,
    city_wall,
    lighthouse,
    monument_column,
    stadium_bowl,
    tv_tower,
)


def draw_dalian_xinghai_square_monument(c, x, base):
    """Dalian Xinghai Square Monument: memorial column on a stepped plinth."""
    monument_column(c, x, base, 13)


def draw_dalian_stadium(c, x, base):
    """Dalian Stadium: modern stadium ring — concrete tiers, roof shell, floodlight
    pylons."""
    stadium_bowl(c, x, base, 25, "partial")


def draw_bangchuidao_lighthouse(c, x, base):
    """Bangchuidao Lighthouse: banded lighthouse on rocks by the sea."""
    lighthouse(c, x, base, 12)


def draw_dalian_tv_tower(c, x, base):
    """Dalian TV Tower: lattice tv tower — tapering shaft, observation pod, antenna."""
    tv_tower(c, x, base, 17, GREY_TILE)


def draw_lushun_fort_russo_japanese(c, x, base):
    """Lushun Fort Russo-Japanese: fortification — heavy crenellated rampart with
    gate."""
    city_wall(c, x, base, 15, 7)


BESPOKE = {
    "dalian": [
        ("dalian-xinghai-square-monument", draw_dalian_xinghai_square_monument, 20),
        ("dalian-stadium", draw_dalian_stadium, 56),
        ("bangchuidao-lighthouse", draw_bangchuidao_lighthouse, 94),
        ("dalian-tv-tower", draw_dalian_tv_tower, 130),
        ("lushun-fort-russo-japanese", draw_lushun_fort_russo_japanese, 162),
    ]
}
