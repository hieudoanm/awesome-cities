"""Bespoke landmark portraits for zhongshan — registered into
BESPOKE_LANDMARKS by the loader at the end of generate_capitals.py.
"""

from _ealib import (
    GREY_TILE,
    IMPERIAL_YELLOW,
    RED_WALL,
    STONE,
    museum_box,
    rgb,
    stadium_bowl,
    temple_hall,
    tower_block,
)


def draw_sun_yat_sen_memorial_hall(c, x, base):
    """Sun Yat-sen Memorial Hall: civic museum — bold horizontal slab, slit
    windows, plinth."""
    museum_box(c, x, base, 18, STONE, GREY_TILE, "pitch")


def draw_zhongshan_museum(c, x, base):
    """Zhongshan Museum: civic museum — bold horizontal slab, slit windows, plinth."""
    museum_box(c, x, base, 16, STONE, GREY_TILE, "curve")


def draw_zhongshan_sports_center_stadium(c, x, base):
    """Zhongshan Sports Center Stadium: modern stadium ring — concrete tiers, roof
    shell, floodlight pylons."""
    stadium_bowl(c, x, base, 27, "partial")


def draw_qijiang_park_tower(c, x, base):
    """Qijiang Park Tower: modern high-rise — glass curtain tower with mullion
    rhythm."""
    tower_block(c, x, base, 4, 14, rgb(140, 170, 200), crown="spike")


def draw_zhongshan_confucius_temple(c, x, base):
    """Zhongshan Confucius Temple: chinese temple hall — columned body under a
    heavy hip roof with lifted eaves."""
    temple_hall(c, x, base, 13, RED_WALL, IMPERIAL_YELLOW)


BESPOKE = {
    "zhongshan": [
        ("sun-yat-sen-memorial-hall", draw_sun_yat_sen_memorial_hall, 20),
        ("zhongshan-museum", draw_zhongshan_museum, 56),
        ("zhongshan-sports-center-stadium", draw_zhongshan_sports_center_stadium, 94),
        ("qijiang-park-tower", draw_qijiang_park_tower, 130),
        ("zhongshan-confucius-temple", draw_zhongshan_confucius_temple, 162),
    ]
}
