"""Bespoke landmark portraits for hohhot — registered into
BESPOKE_LANDMARKS by the loader at the end of generate_capitals.py.
"""

from _ealib import (
    GREY_TILE,
    IMPERIAL_YELLOW,
    INK,
    RED_WALL,
    STONE,
    museum_box,
    rgb,
    stadium_bowl,
    temple_hall,
)


def draw_five_pagoda_temple(c, x, base):
    """Five Pagoda Temple: hohhot's diamond-throne pagoda — the square pedestal
    carrying five miniature stupas, glazed buddha tiles."""
    stone = rgb(210, 196, 168)
    dark = rgb(168, 152, 124)
    # diamond throne pedestal
    c.fill_rect(x - 5, base - 4, x + 5, base, stone)
    c.fill_rect(x - 1, base - 2, x + 1, base, INK)
    c.line(x - 5, base - 4, x + 5, base - 4, dark)
    # five mini stupas on top
    for dx in (-4, -2, 0, 2, 4):
        h = 3 if dx == 0 else 2
        c.fill_rect(x + dx, base - 4 - h, x + dx, base - 4, stone)
        c.fill_poly(
            [
                (x + dx - 1, base - 4 - h),
                (x + dx, base - 5 - h),
                (x + dx + 1, base - 4 - h),
            ],
            dark,
        )


def draw_dazhao_temple(c, x, base):
    """Dazhao Temple: chinese temple hall — columned body under a heavy hip roof
    with lifted eaves."""
    temple_hall(c, x, base, 14, RED_WALL, GREY_TILE)


def draw_xilituzhao_temple(c, x, base):
    """Xilituzhao Temple: chinese temple hall — columned body under a heavy hip
    roof with lifted eaves."""
    temple_hall(c, x, base, 15, RED_WALL, IMPERIAL_YELLOW)


def draw_hohhot_stadium(c, x, base):
    """Hohhot Stadium: modern stadium ring — concrete tiers, roof shell, floodlight
    pylons."""
    stadium_bowl(c, x, base, 24, "partial")


def draw_inner_mongolia_museum(c, x, base):
    """Inner Mongolia Museum: civic museum — bold horizontal slab, slit windows,
    plinth."""
    museum_box(c, x, base, 16, STONE, GREY_TILE, "curve")


BESPOKE = {
    "hohhot": [
        ("five-pagoda-temple", draw_five_pagoda_temple, 20),
        ("dazhao-temple", draw_dazhao_temple, 56),
        ("xilituzhao-temple", draw_xilituzhao_temple, 94),
        ("hohhot-stadium", draw_hohhot_stadium, 130),
        ("inner-mongolia-museum", draw_inner_mongolia_museum, 162),
    ]
}
