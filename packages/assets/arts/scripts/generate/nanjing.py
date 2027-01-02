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
    """Confucius Temple Nanjing: Fuzimiao on the Qinhuai — black-tiled Dacheng hall,
    red lanterns and the great twin-dragon spirit screen along the river."""
    water = rgb(58, 112, 154)
    red = rgb(158, 56, 42)
    darkred = rgb(106, 38, 30)
    tile = rgb(58, 62, 60)
    gold = rgb(204, 154, 52)
    ink = rgb(31, 42, 55)
    c.fill_rect(x - 13, base - 1, x + 13, base, water)
    c.fill_rect(x - 11, base - 5, x - 6, base - 1, red)
    c.line(x - 11, base - 4, x - 6, base - 4, gold)
    c.set(x - 10, base - 3, gold)
    c.set(x - 8, base - 2, gold)
    c.fill_rect(x - 3, base - 7, x + 8, base - 1, red)
    for px in range(x - 2, x + 8, 2):
        c.line(px, base - 6, px, base - 1, darkred)
    c.fill_rect(x + 2, base - 4, x + 4, base - 1, ink)
    c.fill_poly([(x - 5, base - 7), (x + 2, base - 11), (x + 10, base - 7), (x + 8, base - 6), (x - 3, base - 6)], tile)
    c.line(x - 3, base - 8, x + 8, base - 8, rgb(96, 98, 92))
    for lx in (x - 2, x + 7):
        c.set(lx, base - 5, rgb(228, 80, 50))


def draw_xuanwu_lake_pagoda(c, x, base):
    """Xuanwu Lake Pagoda: multi-eaved pagoda — stacked storeys, flying roofs,
    finial mast."""
    pagoda(c, x, base, 6, 6, RED_WALL, TEMPLE_GREEN)


def draw_nanjing_olympic_sports_centre(c, x, base):
    """Nanjing Olympic Sports Centre: the huge saddle-roof stadium crossed by two
    outward-slanting 361-metre Jinling-red arches."""
    concrete = rgb(174, 176, 170)
    dark = rgb(100, 106, 108)
    red = rgb(188, 48, 40)
    seat = rgb(72, 112, 152)
    grass = rgb(62, 132, 83)
    c.fill_ellipse(x, base - 4, 14, 5, concrete)
    c.fill_ellipse(x, base - 4, 11, 3, seat)
    c.fill_ellipse(x, base - 4, 8, 2, grass)
    c.fill_poly([(x - 12, base - 7), (x, base - 10), (x + 12, base - 7), (x + 8, base - 6), (x - 8, base - 6)], rgb(220, 220, 212))
    c.line(x - 15, base, x - 2, base - 14, red)
    c.line(x - 14, base, x - 1, base - 14, red)
    c.line(x + 15, base, x + 2, base - 14, red)
    c.line(x + 14, base, x + 1, base - 14, red)
    c.line(x - 2, base - 14, x + 2, base - 14, dark)

BESPOKE = {
    "nanjing": [
        ("sun-yat-sen-mausoleum", draw_sun_yat_sen_mausoleum, 20),
        ("nanjing-city-wall-zhonghua-gate", draw_nanjing_city_wall_zhonghua_gate, 56),
        ("confucius-temple-nanjing", draw_confucius_temple_nanjing, 94),
        ("xuanwu-lake-pagoda", draw_xuanwu_lake_pagoda, 130),
        ("nanjing-olympic-sports-centre", draw_nanjing_olympic_sports_centre, 162),
    ]
}
