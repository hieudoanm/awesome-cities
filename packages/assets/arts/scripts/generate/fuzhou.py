"""Bespoke landmark portraits for fuzhou — registered into
BESPOKE_LANDMARKS by the loader at the end of generate_capitals.py.
"""

from _ealib import (
    GOLD,
    GREY_TILE,
    RED_WALL,
    church,
    city_wall,
    rgb,
    stadium_bowl,
    temple_hall,
)


def draw_white_pagoda_fuzhou(c, x, base):
    """White Pagoda of fuzhou: the slim white octagonal pagoda on yu hill — seven
    plastered tiers, each eave lifting."""
    white = rgb(238, 236, 228)
    dark = rgb(160, 152, 140)
    w = 5
    y = base
    for _ in range(7):
        c.fill_rect(x - w // 2, y - 1, x + w // 2, y, white)
        c.fill_rect(x - w // 2 - 1, y - 1, x + w // 2 + 1, y - 1, dark)
        y -= 2
    c.line(x, y, x, y - 1, dark)
    c.set(x, y - 2, GOLD)


def draw_xichan_temple(c, x, base):
    """Xichan Temple: chinese temple hall — columned body under a heavy hip roof
    with lifted eaves."""
    temple_hall(c, x, base, 15, RED_WALL, GREY_TILE)


def draw_fuzhou_cathedral(c, x, base):
    """Fuzhou Cathedral: gabled church nave with spire."""
    church(c, x, base, rgb(216, 200, 170), GREY_TILE, 13)


def draw_fuzhou_olympic_stadium(c, x, base):
    """Fuzhou Olympic Stadium: modern stadium ring — concrete tiers, roof shell,
    floodlight pylons."""
    stadium_bowl(c, x, base, 24, "partial")


def draw_three_lanes_gate(c, x, base):
    """Three Lanes Gate: crenellated city wall section with arched gate tower."""
    city_wall(c, x, base, 17)


BESPOKE = {
    "fuzhou": [
        ("white-pagoda-fuzhou", draw_white_pagoda_fuzhou, 20),
        ("xichan-temple", draw_xichan_temple, 56),
        ("fuzhou-cathedral", draw_fuzhou_cathedral, 94),
        ("fuzhou-olympic-stadium", draw_fuzhou_olympic_stadium, 130),
        ("three-lanes-gate", draw_three_lanes_gate, 162),
    ]
}
