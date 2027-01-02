"""Bespoke landmark portraits for yinchuan — registered into
BESPOKE_LANDMARKS by the loader at the end of generate_capitals.py.
"""

from _ealib import (
    rgb,
    INK,
    GOLD,
    RED_WALL,
    RUST_TILE,
    TEMPLE_GREEN,
    gate_tower,
    mosque,
    pagoda,
    stadium_bowl,
)


def draw_western_xia_mausoleum_pagoda(c, x, base):
    """Western Xia Mausoleum: the oriental pyramids — rammed-earth stepped
    tumulus rising in the desert beneath the helan mountains."""
    earth = rgb(190, 150, 104)
    dark = rgb(148, 112, 74)
    sand = rgb(220, 183, 105)
    # the desert floor
    c.fill_rect(x - 9, base - 1, x + 9, base, sand)
    # the great tumulus — stepped rammed-earth pyramid, flat topped
    c.fill_poly([(x - 5, base - 1), (x - 2, base - 10), (x + 2, base - 10), (x + 5, base - 1)], earth)
    c.line(x - 5, base - 1, x - 2, base - 10, dark)
    c.line(x + 2, base - 10, x + 5, base - 1, dark)
    # rammed-earth course lines — horizontal strata
    for yy in range(base - 8, base - 1, 2):
        c.line(x - 3, yy, x + 3, yy, dark)
    c.line(x - 2, base - 10, x + 2, base - 10, dark)
    # a second smaller mound — the clustered royal tombs
    c.fill_poly([(x + 5, base - 1), (x + 7, base - 4), (x + 9, base - 1)], earth)
    c.line(x + 7, base - 4, x + 9, base - 1, dark)


def draw_haibao_pagoda_temple(c, x, base):
    """Haibao Pagoda Temple: multi-eaved pagoda — stacked storeys, flying roofs,
    finial mast."""
    pagoda(c, x, base, 5, 9, RED_WALL, TEMPLE_GREEN)


def draw_yinchuan_mosque(c, x, base):
    """Yinchuan Mosque: the nanguan mosque — green persian dome on a drum,
    slender pair of arab-style minarets, crescent finial."""
    white = rgb(240, 238, 232)
    dark = rgb(192, 188, 180)
    green = rgb(70, 140, 90)
    # prayer hall — white mass
    c.fill_rect(x - 5, base - 4, x + 5, base, white)
    c.line(x - 5, base - 4, x + 5, base - 4, dark)
    c.fill_rect(x - 1, base - 3, x + 1, base, INK)
    # green persian dome on a light drum
    c.fill_rect(x - 2, base - 6, x + 2, base - 4, white)
    c.fill_ellipse(x, base - 6, 3, 2, green)
    c.fill_circle(x, base - 8, 1, green)
    c.line(x, base - 9, x, base - 10, GOLD)
    # slender arab minarets — pencil pair with balcony rings
    for mx in (x - 7, x + 7):
        c.line(mx, base, mx, base - 10, white)
        c.line(mx - 1, base - 6, mx + 1, base - 6, dark)
        c.line(mx - 1, base - 8, mx + 1, base - 8, dark)
        c.fill_poly([(mx - 1, base - 10), (mx, base - 12), (mx + 1, base - 10)], green)


def draw_yinchuan_stadium(c, x, base):
    """Yinchuan Stadium: the helan-shadowed arena — white ring with
    translucent full canopy ring, blue seat hint."""
    white = rgb(236, 238, 240)
    dark = rgb(182, 184, 188)
    blue = rgb(90, 130, 175)
    width = 24
    x0 = x - width // 2
    c.fill_rect(x0 + 2, base - 5, x0 + width - 2, base, rgb(140, 146, 152))
    # blue seat hint
    c.line(x0 + 2, base - 3, x0 + width - 2, base - 3, blue)
    # full translucent canopy ring — floating ellipse
    c.fill_ellipse(x, base - 8, width // 2 - 1, 2, white)
    c.line(x0 + 2, base - 8, x0 + width - 2, base - 8, dark)
    # rib spokes under the canopy
    for px in range(x0 + 4, x0 + width - 2, 4):
        c.line(px, base - 7, px, base - 5, dark)


def draw_drum_tower_yinchuan(c, x, base):
    """Drum Tower of Yinchuan: the crossroads tower — arched brick podium
    carrying the two-eaved timber drum pavilion, city-centre axis."""
    brick = rgb(150, 146, 140)
    dark = rgb(112, 108, 102)
    timber = rgb(150, 84, 52)
    roof = rgb(84, 86, 92)
    # brick podium — arched passage through the crossroads
    c.fill_rect(x - 6, base - 4, x + 6, base, brick)
    c.fill_rect(x - 1, base - 3, x + 1, base, INK)
    c.fill_ellipse(x, base - 3, 1, 1, INK)
    # battlement teeth on the podium
    for px in range(x - 6, x + 6, 3):
        c.fill_rect(px, base - 5, px + 1, base - 4, brick)
    c.line(x - 6, base - 4, x + 6, base - 4, dark)
    # two-eaved timber pavilion astride
    c.fill_rect(x - 3, base - 8, x + 3, base - 5, timber)
    c.fill_poly([(x - 4, base - 8), (x - 3, base - 10), (x + 3, base - 10), (x + 4, base - 8)], roof)
    c.fill_rect(x - 2, base - 12, x + 2, base - 10, timber)
    c.fill_poly([(x - 3, base - 12), (x, base - 14), (x + 3, base - 12)], roof)
    c.line(x, base - 14, x, base - 15, GOLD)



BESPOKE = {
    "yinchuan": [
        ("western-xia-mausoleum-pagoda", draw_western_xia_mausoleum_pagoda, 20),
        ("haibao-pagoda-temple", draw_haibao_pagoda_temple, 56),
        ("yinchuan-mosque", draw_yinchuan_mosque, 94),
        ("yinchuan-stadium", draw_yinchuan_stadium, 130),
        ("drum-tower-yinchuan", draw_drum_tower_yinchuan, 162),
    ]
}
