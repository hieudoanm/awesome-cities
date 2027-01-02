"""Bespoke landmark portraits for zhaoqing — registered into
BESPOKE_LANDMARKS by the loader at the end of generate_capitals.py.
"""

from _ealib import (
    GREY_TILE,
    RED_WALL,
    city_wall,
    hip_roof,
    museum_box,
    pagoda,
    rgb,
    temple_hall,
)


def draw_chongxi_pagoda(c, x, base):
    """Chongxi Pagoda: Zhaoqing's 1585 octagonal river-locking pagoda —
    nine exterior storeys of brick, tall and densely eaved."""
    pagoda(c, x, base, 7, 7, rgb(170, 116, 82), rgb(96, 88, 80), taper=1)


def draw_yuejiang_tower(c, x, base):
    """Yuejiang Tower: the riverside Ming academy tower — two broad
    roofed storeys looking over the Xi River."""
    c.fill_rect(x - 10, base - 1, x + 10, base, rgb(72, 116, 150))
    temple_hall(c, x, base, 10, RED_WALL, GREY_TILE, roof_rise=3)
    hip_roof(c, x - 4, x + 4, base - 9, 2, GREY_TILE, ridge=False)


def draw_piyun_tower(c, x, base):
    """Piyun Tower: the watchtower rising from Zhaoqing's rare surviving
    Song brick city wall."""
    city_wall(c, x, base, 18, height=6)
    temple_hall(c, x, base - 7, 6, RED_WALL, GREY_TILE, roof_rise=2, steps=False)


def draw_zhaoqing_museum(c, x, base):
    """Zhaoqing Museum: compact civic museum mass with a shallow dark
    pitched roof."""
    museum_box(c, x, base, 16, rgb(196, 186, 168), rgb(98, 96, 90), "pitch")


def draw_deqing_confucian_temple(c, x, base):
    """Deqing Confucian Temple: the Song-Yuan Dacheng hall — south
    China's treasured timber hall under a double-eaved grey roof."""
    temple_hall(c, x, base, 15, rgb(158, 72, 48), GREY_TILE, roof_rise=4)
    hip_roof(c, x - 5, x + 5, base - 9, 2, GREY_TILE, ridge=False)


BESPOKE = {
    "zhaoqing": [
        ("chongxi-pagoda", draw_chongxi_pagoda, 20),
        ("yuejiang-tower", draw_yuejiang_tower, 56),
        ("piyun-tower-zhaoqing", draw_piyun_tower, 94),
        ("zhaoqing-museum", draw_zhaoqing_museum, 130),
        ("deqing-confucian-temple", draw_deqing_confucian_temple, 162),
    ]
}
