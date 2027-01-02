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
    """Zhongshan Bridge: Lanzhou's iron truss bridge across the Yellow River —
    triangular steel spans, not masonry arches."""
    iron = rgb(72, 92, 92)
    rust = rgb(138, 82, 48)
    yellowwater = rgb(164, 138, 72)
    dark = rgb(32, 28, 26)
    c.fill_rect(x - 15, base - 1, x + 15, base, yellowwater)
    c.line(x - 15, base - 4, x + 15, base - 4, iron)
    c.line(x - 14, base - 8, x + 14, base - 8, iron)
    for px in range(x - 14, x + 14, 5):
        c.line(px, base - 4, px + 5, base - 8, rust)
        c.line(px, base - 8, px + 5, base - 4, rust)
        c.line(px, base - 8, px, base - 4, iron)
    for px in (x - 12, x, x + 12):
        c.line(px, base - 4, px, base, dark)

def draw_yellow_river_mother_statue(c, x, base):
    """Yellow River Mother Statue: memorial column on a stepped plinth."""
    monument_column(c, x, base, 15)


def draw_lanzhou_stadium(c, x, base):
    """Lanzhou Stadium: broad riverside oval with yellow-earth seating and a
    rugged loess hill silhouette behind it."""
    loess = rgb(174, 142, 82)
    grey = rgb(164, 166, 158)
    yellow = rgb(198, 156, 58)
    green = rgb(58, 132, 72)
    c.fill_poly([(x - 15, base - 8), (x - 8, base - 13), (x - 2, base - 9)], loess)
    c.fill_poly([(x + 1, base - 8), (x + 9, base - 14), (x + 15, base - 8)], loess)
    c.fill_ellipse(x, base - 4, 14, 6, grey)
    c.fill_ellipse(x, base - 4, 10, 4, yellow)
    c.fill_ellipse(x, base - 4, 7, 2, green)
    c.fill_rect(x - 7, base - 4, x + 7, base - 2, green)

def draw_xiguan_mosque(c, x, base):
    """Xiguan Mosque: Lanzhou's major mosque — broad green central dome with
    two tall hexagonal minarets and crescent finials."""
    wall = rgb(210, 196, 158)
    green = rgb(58, 132, 88)
    darkgreen = rgb(38, 96, 62)
    gold = rgb(216, 178, 74)
    ink = rgb(32, 28, 26)
    c.fill_rect(x - 10, base - 8, x + 10, base, wall)
    c.fill_rect(x - 3, base - 5, x + 3, base, ink)
    c.fill_circle(x, base - 10, 6, green)
    c.fill_rect(x - 6, base - 10, x + 6, base - 7, green)
    c.line(x, base - 16, x, base - 19, gold)
    for tx in (x - 12, x + 12):
        c.fill_rect(tx - 2, base - 18, tx + 2, base, wall)
        c.fill_circle(tx, base - 19, 3, darkgreen)
        c.line(tx, base - 22, tx, base - 24, gold)

BESPOKE = {
    "lanzhou": [
        ("white-pagoda-lanzhou", draw_white_pagoda_lanzhou, 20),
        ("zhongshan-bridge", draw_zhongshan_bridge, 56),
        ("yellow-river-mother-statue", draw_yellow_river_mother_statue, 94),
        ("lanzhou-stadium", draw_lanzhou_stadium, 130),
        ("xiguan-mosque", draw_xiguan_mosque, 162),
    ]
}
