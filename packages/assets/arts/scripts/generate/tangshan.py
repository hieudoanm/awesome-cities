"""Bespoke landmark portraits for tangshan — registered into
BESPOKE_LANDMARKS by the loader at the end of generate_capitals.py.
"""

from _ealib import (
    INK,
    GOLD,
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
    """Tangshan Earthquake Memorial: the black granite wall of names — long
    sombre inscribed slab leaning over the still reflecting pool, for the
    240,000 lost in 1976."""
    black = rgb(52, 54, 58)
    dark = rgb(34, 36, 40)
    water = rgb(90, 120, 150)
    width = 20
    x0 = x - width // 2
    # the reflecting pool — still water foreground
    c.fill_rect(x0, base - 1, x0 + width, base, water)
    # the wall of names — long black slab, slightly leaning
    c.fill_poly([(x0 + 1, base - 1), (x0 + 2, base - 8), (x0 + width - 2, base - 7), (x0 + width - 1, base - 1)], black)
    c.line(x0 + 2, base - 8, x0 + width - 2, base - 7, dark)
    # inscribed name ranks — faint light rows down the slab
    for yy in range(base - 6, base - 1, 2):
        c.line(x0 + 3, yy, x0 + width - 3, yy, rgb(90, 94, 100))
    # the crack motif — jagged relief line down the face
    c.line(x0 + width // 2, base - 7, x0 + width // 2 - 1, base - 4, rgb(140, 144, 150))
    c.line(x0 + width // 2 - 1, base - 4, x0 + width // 2 + 1, base - 1, rgb(140, 144, 150))


def draw_kailuan_museum(c, x, base):
    """Kailuan Museum: the coal-mine museum — red-brick colliery halls under
    the steel pithead frame, winding wheel of the first machine mine."""
    brick = rgb(172, 88, 62)
    dark = rgb(132, 64, 46)
    steel = rgb(110, 116, 124)
    # brick colliery hall — industrial victorian mass
    c.fill_rect(x - 5, base - 4, x + 5, base, brick)
    for px in range(x - 4, x + 5, 2):
        c.line(px, base - 4, px, base, dark)
    # sawtooth roof — industrial north-light profile
    c.fill_poly([(x - 5, base - 4), (x - 3, base - 7), (x - 1, base - 4), (x + 1, base - 7), (x + 3, base - 4), (x + 5, base - 6), (x + 5, base - 4)], brick)
    c.line(x - 3, base - 7, x - 1, base - 4, dark)
    # the pithead frame — steel a-frame derrick with wheel
    c.line(x + 6, base, x + 7, base - 10, steel)
    c.line(x + 9, base, x + 8, base - 10, steel)
    c.line(x + 7, base - 10, x + 8, base - 10, steel)
    c.fill_circle(x + 7, base - 11, 1, steel)
    c.line(x + 6, base - 5, x + 9, base - 5, steel)


def draw_tangshan_sports_center_stadium(c, x, base):
    """Tangshan Sports Center Stadium: the phoenix-city arena — ring with
    sweeping wing-form canopy lifting like the reborn city's bird."""
    white = rgb(234, 236, 238)
    dark = rgb(180, 182, 186)
    width = 24
    x0 = x - width // 2
    c.fill_rect(x0 + 2, base - 4, x0 + width - 2, base, rgb(130, 136, 142))
    c.line(x0 + 2, base - 4, x0 + width - 2, base - 4, dark)
    # the phoenix wing — rising curved canopy high on the right
    c.fill_poly([(x0 + 4, base - 4), (x0 + width - 6, base - 11), (x0 + width - 2, base - 6), (x0 + width - 4, base - 4)], white)
    c.line(x0 + width - 6, base - 11, x0 + width - 2, base - 6, dark)
    c.line(x0 + 4, base - 4, x0 + width - 6, base - 11, dark)
    # feather rib hints
    for px in range(x0 + 8, x0 + width - 4, 4):
        c.line(px, base - 7, px + 2, base - 8, dark)


def draw_dachengshan_pagoda(c, x, base):
    """Dachengshan Pagoda: the hill pagoda over tangshan — five diminishing
    tiers of grey tile eaves on the wooded dacheng hill."""
    timber = rgb(150, 100, 60)
    roof = rgb(84, 86, 92)
    hill = rgb(96, 128, 88)
    # the wooded hill footing
    c.fill_poly([(x - 8, base), (x - 4, base - 3), (x + 4, base - 3), (x + 8, base)], hill)
    # five diminishing tiers — the tall pagoda
    for tier in range(5):
        tw = 4 - tier // 2 - (1 if tier >= 3 else 0)
        tw = max(1, 4 - tier)
        ty = base - 3 - tier * 3
        c.fill_rect(x - tw + 1, ty - 2, x + tw - 1, ty, timber)
        c.fill_poly([(x - tw, ty - 2), (x, ty - 3), (x + tw, ty - 2)], roof)
    # finial spire
    c.line(x, base - 17, x, base - 19, GOLD)


def draw_tangshan_nanhu_park_tower(c, x, base):
    """Nanhu Park Tower: the lakeside viewing tower of the reclaimed
    mining-subsidence park — slender drum-topped shaft over the water."""
    white = rgb(232, 234, 236)
    dark = rgb(178, 180, 184)
    water = rgb(96, 132, 164)
    glass = rgb(120, 170, 200)
    # the lake strip
    c.fill_rect(x - 7, base - 1, x + 7, base, water)
    # slender shaft — slightly tapering
    c.fill_poly([(x - 1, base - 1), (x - 1, base - 13), (x + 1, base - 13), (x + 2, base - 1)], white)
    c.line(x - 1, base - 1, x - 1, base - 13, dark)
    # drum-topped pod — wider cylinder cap
    c.fill_rect(x - 3, base - 16, x + 3, base - 13, glass)
    c.line(x - 3, base - 16, x + 3, base - 16, dark)
    c.fill_rect(x - 2, base - 17, x + 2, base - 16, white)
    # needle
    c.line(x, base - 17, x, base - 19, dark)



BESPOKE = {
    "tangshan": [
        ("tangshan-earthquake-memorial", draw_tangshan_earthquake_memorial, 20),
        ("kailuan-museum", draw_kailuan_museum, 56),
        ("tangshan-sports-center-stadium", draw_tangshan_sports_center_stadium, 94),
        ("dachengshan-pagoda", draw_dachengshan_pagoda, 130),
        ("tangshan-nanhu-park-tower", draw_tangshan_nanhu_park_tower, 162),
    ]
}
