"""Bespoke landmark portraits for yiwu — registered into
BESPOKE_LANDMARKS by the loader at the end of generate_capitals.py.
"""

from _ealib import (
    GREY_TILE,
    INK,
    RED_WALL,
    hip_roof,
    museum_box,
    pagoda,
    rgb,
    temple_hall,
)


def draw_guyue_bridge(c, x, base):
    """Guyue Bridge: the 1213 Southern Song stone bridge — rare single
    five-sided arch springing over Longxi stream."""
    stone = rgb(198, 186, 164)
    dark = rgb(150, 138, 118)
    water = rgb(72, 116, 150)
    c.fill_rect(x - 12, base - 1, x + 12, base, water)
    # five straight arch chords, not a round roman arch
    c.fill_rect(x - 11, base - 4, x + 11, base - 2, stone)
    c.fill_poly([(-6 + x, base - 1), (-3 + x, base - 3), (x, base - 4), (3 + x, base - 3), (6 + x, base - 1)], water)
    c.line(x - 11, base - 5, x + 11, base - 5, dark)
    for px in range(x - 9, x + 10, 4):
        c.set(px, base - 6, stone)


def draw_daan_temple_pagoda(c, x, base):
    """Da'an Temple Pagoda: Xiuhu Park's hexagonal five-storey Song
    brick-and-wood pagoda."""
    pagoda(c, x, base, 5, 7, rgb(166, 112, 78), rgb(92, 78, 64), taper=1)


def draw_huangshan_bamian_hall(c, x, base):
    """Huangshan Bamian Hall: the ornate Qing timber ancestral residence —
    broad carved wooden front under layered tiled roofs."""
    timber = rgb(128, 82, 50)
    c.fill_rect(x - 9, base - 5, x + 9, base, timber)
    for cx in range(x - 7, x + 8, 3):
        c.line(cx, base - 5, cx, base, rgb(94, 58, 34))
    c.fill_rect(x - 2, base - 3, x + 1, base, INK)
    hip_roof(c, x - 10, x + 10, base - 5, 3, GREY_TILE)
    hip_roof(c, x - 5, x + 5, base - 9, 2, GREY_TILE, ridge=False)


def draw_yiwu_museum(c, x, base):
    """Yiwu Museum: the city history museum — compact modern slab with
    a pitched civic roof."""
    museum_box(c, x, base, 17, rgb(194, 184, 164), rgb(104, 102, 94), "pitch")


def draw_shuanglin_iron_pagoda(c, x, base):
    """Shuanglin Iron Pagoda: the rare cast-iron pagoda surviving from
    the great Shuanglin monastery — dark slender stacked spire."""
    pagoda(c, x, base, 6, 5, rgb(84, 76, 68), rgb(52, 50, 48), taper=1)


BESPOKE = {
    "yiwu": [
        ("guyue-bridge", draw_guyue_bridge, 20),
        ("daan-temple-pagoda", draw_daan_temple_pagoda, 56),
        ("huangshan-bamian-hall", draw_huangshan_bamian_hall, 94),
        ("yiwu-museum", draw_yiwu_museum, 130),
        ("shuanglin-iron-pagoda", draw_shuanglin_iron_pagoda, 162),
    ]
}
