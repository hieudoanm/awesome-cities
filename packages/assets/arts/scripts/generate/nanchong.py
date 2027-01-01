"""Bespoke landmark portraits for nanchong — registered into
BESPOKE_LANDMARKS by the loader at the end of generate_capitals.py.
"""

from _ealib import (
    GREY_TILE,
    IMPERIAL_YELLOW,
    RED_WALL,
    STONE,
    TEMPLE_GREEN,
    ancient_town,
    museum_box,
    pagoda,
    stadium_bowl,
    temple_hall,
)


def draw_langzhong_ancient_city(c, x, base):
    """Langzhong Ancient City: ancient-town skyline — whitewashed walls, stepping
    dark tile roofs."""
    ancient_town(c, x, base, 18)


def draw_nanchong_museum(c, x, base):
    """Nanchong Museum: civic museum — bold horizontal slab, slit windows, plinth."""
    museum_box(c, x, base, 15, STONE, GREY_TILE, "pitch")


def draw_nanchong_sports_center_stadium(c, x, base):
    """Nanchong Sports Center Stadium: modern stadium ring — concrete tiers, roof
    shell, floodlight pylons."""
    stadium_bowl(c, x, base, 28, "full")


def draw_nanchong_confucius_temple(c, x, base):
    """Nanchong Confucius Temple: chinese temple hall — columned body under a heavy
    hip roof with lifted eaves."""
    temple_hall(c, x, base, 14, RED_WALL, TEMPLE_GREEN)


def draw_white_pagoda_nanchong(c, x, base):
    """White Pagoda Nanchong: multi-eaved pagoda — stacked storeys, flying roofs,
    finial mast."""
    pagoda(c, x, base, 4, 7, RED_WALL, IMPERIAL_YELLOW)


BESPOKE = {
    "nanchong": [
        ("langzhong-ancient-city", draw_langzhong_ancient_city, 20),
        ("nanchong-museum", draw_nanchong_museum, 56),
        ("nanchong-sports-center-stadium", draw_nanchong_sports_center_stadium, 94),
        ("nanchong-confucius-temple", draw_nanchong_confucius_temple, 130),
        ("white-pagoda-nanchong", draw_white_pagoda_nanchong, 162),
    ]
}
