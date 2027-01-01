"""Bespoke landmark portraits for nanjing — registered into
BESPOKE_LANDMARKS by the loader at the end of generate_capitals.py.
"""

from _ealib import (
    GOLD,
    GREY_TILE,
    INK,
    RED_WALL,
    TEMPLE_GREEN,
    city_wall,
    hip_roof,
    pagoda,
    rgb,
    stadium_bowl,
    temple_hall,
)


def draw_sun_yat_sen_mausoleum(c, x, base):
    """Sun Yat-sen Mausoleum: the blue-glazed memorial climbing purple mountain —
    the long white stair axis up to the sapphire-roofed sacrifice hall."""
    white = rgb(232, 230, 222)
    blue = rgb(70, 100, 160)
    # the climbing stair axis
    for i in range(4):
        y0 = base - i * 2
        c.fill_rect(x - 8 + i, y0 - 1, x + 8 - i, y0, white)
    # sacrifice hall crowning the axis
    y = base - 8
    c.fill_rect(x - 4, y - 3, x + 4, y, white)
    c.fill_rect(x - 1, y - 2, x + 1, y, INK)
    hip_roof(c, x - 6, x + 6, y - 3, 3, blue)
    c.set(x, y - 6, GOLD)


def draw_nanjing_city_wall_zhonghua_gate(c, x, base):
    """Zhonghua Gate: the great barbican of nanjing's ming wall — three deep arched
    vaults in series, ramparts running up the flanks."""
    city_wall(c, x, base, 18, 7)


def draw_confucius_temple_nanjing(c, x, base):
    """Confucius Temple Nanjing: chinese temple hall — columned body under a heavy
    hip roof with lifted eaves."""
    temple_hall(c, x, base, 15, RED_WALL, GREY_TILE)


def draw_xuanwu_lake_pagoda(c, x, base):
    """Xuanwu Lake Pagoda: multi-eaved pagoda — stacked storeys, flying roofs,
    finial mast."""
    pagoda(c, x, base, 6, 6, RED_WALL, TEMPLE_GREEN)


def draw_nanjing_olympic_sports_centre(c, x, base):
    """Nanjing Olympic Sports Centre: modern stadium ring — concrete tiers, roof
    shell, floodlight pylons."""
    stadium_bowl(c, x, base, 28, "full")


BESPOKE = {
    "nanjing": [
        ("sun-yat-sen-mausoleum", draw_sun_yat_sen_mausoleum, 20),
        ("nanjing-city-wall-zhonghua-gate", draw_nanjing_city_wall_zhonghua_gate, 56),
        ("confucius-temple-nanjing", draw_confucius_temple_nanjing, 94),
        ("xuanwu-lake-pagoda", draw_xuanwu_lake_pagoda, 130),
        ("nanjing-olympic-sports-centre", draw_nanjing_olympic_sports_centre, 162),
    ]
}
