"""Bespoke landmark portraits for bao-an — registered into
BESPOKE_LANDMARKS by the loader at the end of generate_capitals.py.
"""

from _ealib import (
    IMPERIAL_YELLOW,
    RED_WALL,
    rgb,
    stadium_bowl,
    temple_hall,
    tower_block,
)


def draw_fenghuang_temple(c, x, base):
    """Fenghuang Temple: chinese temple hall — columned body under a heavy hip roof
    with lifted eaves."""
    temple_hall(c, x, base, 14, RED_WALL, IMPERIAL_YELLOW)


def draw_bao_an_stadium(c, x, base):
    """Bao'an Stadium: modern stadium ring — concrete tiers, roof shell, floodlight
    pylons."""
    stadium_bowl(c, x, base, 31, "partial")


def draw_shenzhen_bay_sports_center(c, x, base):
    """Shenzhen Bay Sports Center: modern stadium ring — concrete tiers, roof
    shell, floodlight pylons."""
    stadium_bowl(c, x, base, 26, "partial")


def draw_xixiang_temple(c, x, base):
    """Xixiang Temple: chinese temple hall — columned body under a heavy hip roof
    with lifted eaves."""
    temple_hall(c, x, base, 12, RED_WALL, IMPERIAL_YELLOW)


def draw_bao_an_library_tower(c, x, base):
    """Bao'an Library Tower: modern high-rise — glass curtain tower with mullion
    rhythm."""
    tower_block(c, x, base, 4, 17, rgb(140, 170, 200), crown="spike")


BESPOKE = {
    "bao-an": [
        ("fenghuang-temple", draw_fenghuang_temple, 20),
        ("bao-an-stadium", draw_bao_an_stadium, 56),
        ("shenzhen-bay-sports-center", draw_shenzhen_bay_sports_center, 94),
        ("xixiang-temple", draw_xixiang_temple, 130),
        ("bao-an-library-tower", draw_bao_an_library_tower, 162),
    ]
}
