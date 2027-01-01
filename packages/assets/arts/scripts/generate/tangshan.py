"""Bespoke landmark portraits for tangshan — registered into
BESPOKE_LANDMARKS by the loader at the end of generate_capitals.py.
"""

from _ealib import (
    GREY_TILE,
    IMPERIAL_YELLOW,
    RED_WALL,
    STONE,
    monument_column,
    museum_box,
    pagoda,
    rgb,
    stadium_bowl,
    tower_block,
)


def draw_tangshan_earthquake_memorial(c, x, base):
    """Tangshan Earthquake Memorial: memorial column on a stepped plinth."""
    monument_column(c, x, base, 14)


def draw_kailuan_museum(c, x, base):
    """Kailuan Museum: civic museum — bold horizontal slab, slit windows, plinth."""
    museum_box(c, x, base, 14, STONE, GREY_TILE, "flat")


def draw_tangshan_sports_center_stadium(c, x, base):
    """Tangshan Sports Center Stadium: modern stadium ring — concrete tiers, roof
    shell, floodlight pylons."""
    stadium_bowl(c, x, base, 27, "partial")


def draw_dachengshan_pagoda(c, x, base):
    """Dachengshan Pagoda: multi-eaved pagoda — stacked storeys, flying roofs,
    finial mast."""
    pagoda(c, x, base, 6, 6, RED_WALL, IMPERIAL_YELLOW)


def draw_tangshan_nanhu_park_tower(c, x, base):
    """Tangshan Nanhu Park Tower: modern high-rise — glass curtain tower with
    mullion rhythm."""
    tower_block(c, x, base, 5, 15, rgb(140, 170, 200), crown="spike")


BESPOKE = {
    "tangshan": [
        ("tangshan-earthquake-memorial", draw_tangshan_earthquake_memorial, 20),
        ("kailuan-museum", draw_kailuan_museum, 56),
        ("tangshan-sports-center-stadium", draw_tangshan_sports_center_stadium, 94),
        ("dachengshan-pagoda", draw_dachengshan_pagoda, 130),
        ("tangshan-nanhu-park-tower", draw_tangshan_nanhu_park_tower, 162),
    ]
}
