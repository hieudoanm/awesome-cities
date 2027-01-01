"""Bespoke landmark portraits for daqing — registered into
BESPOKE_LANDMARKS by the loader at the end of generate_capitals.py.
"""

from _ealib import (
    GREY_TILE,
    STONE,
    monument_column,
    museum_box,
    stadium_bowl,
    tv_tower,
)


def draw_iron_man_wang_jinxi_memorial(c, x, base):
    """Iron Man Wang Jinxi Memorial: memorial column on a stepped plinth."""
    monument_column(c, x, base, 12)


def draw_daqing_museum(c, x, base):
    """Daqing Museum: civic museum — bold horizontal slab, slit windows, plinth."""
    museum_box(c, x, base, 18, STONE, GREY_TILE, "pitch")


def draw_daqing_olympic_stadium(c, x, base):
    """Daqing Olympic Stadium: modern stadium ring — concrete tiers, roof shell,
    floodlight pylons."""
    stadium_bowl(c, x, base, 28, "full")


def draw_daqing_oil_field_monument(c, x, base):
    """Daqing Oil Field Monument: memorial column on a stepped plinth."""
    monument_column(c, x, base, 12)


def draw_daqing_radio_tv_tower(c, x, base):
    """Daqing Radio Tv Tower: lattice tv tower — tapering shaft, observation pod,
    antenna."""
    tv_tower(c, x, base, 19, GREY_TILE)


BESPOKE = {
    "daqing": [
        ("iron-man-wang-jinxi-memorial", draw_iron_man_wang_jinxi_memorial, 20),
        ("daqing-museum", draw_daqing_museum, 56),
        ("daqing-olympic-stadium", draw_daqing_olympic_stadium, 94),
        ("daqing-oil-field-monument", draw_daqing_oil_field_monument, 130),
        ("daqing-radio-tv-tower", draw_daqing_radio_tv_tower, 162),
    ]
}
