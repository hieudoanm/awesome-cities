"""Bespoke landmark portraits for lanzhou — registered into
BESPOKE_LANDMARKS by the loader at the end of generate_capitals.py.
"""

from _ealib import (
    GOLD,
    arch_bridge,
    monument_column,
    mosque,
    rgb,
    stadium_bowl,
)


def draw_white_pagoda_lanzhou(c, x, base):
    """White Pagoda of lanzhou: the solid white tibetan dagoba crowning the hill
    across the yellow river — bulb dome on the tiered base."""
    white = rgb(238, 236, 228)
    dark = rgb(200, 196, 186)
    # tiered square base
    c.fill_rect(x - 4, base - 2, x + 4, base, white)
    c.fill_rect(x - 3, base - 3, x + 3, base - 2, white)
    c.fill_rect(x - 2, base - 4, x + 2, base - 3, white)
    # dagoba bulb + spire rings
    c.fill_circle(x, base - 6, 2, white)
    c.line(x, base - 8, x, base - 11, dark)
    c.set(x, base - 12, GOLD)


def draw_zhongshan_bridge(c, x, base):
    """Zhongshan Bridge: multi-arched stone bridge over the water."""
    arch_bridge(c, x, base, 24, 3)


def draw_yellow_river_mother_statue(c, x, base):
    """Yellow River Mother Statue: memorial column on a stepped plinth."""
    monument_column(c, x, base, 15)


def draw_lanzhou_stadium(c, x, base):
    """Lanzhou Stadium: modern stadium ring — concrete tiers, roof shell,
    floodlight pylons."""
    stadium_bowl(c, x, base, 30, "full")


def draw_xiguan_mosque(c, x, base):
    """Xiguan Mosque: domed mosque with twin minarets."""
    mosque(c, x, base, rgb(80, 130, 170), 14)


BESPOKE = {
    "lanzhou": [
        ("white-pagoda-lanzhou", draw_white_pagoda_lanzhou, 20),
        ("zhongshan-bridge", draw_zhongshan_bridge, 56),
        ("yellow-river-mother-statue", draw_yellow_river_mother_statue, 94),
        ("lanzhou-stadium", draw_lanzhou_stadium, 130),
        ("xiguan-mosque", draw_xiguan_mosque, 162),
    ]
}
