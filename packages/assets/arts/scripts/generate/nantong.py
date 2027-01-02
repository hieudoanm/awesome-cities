"""Bespoke landmark portraits for nantong — registered into
BESPOKE_LANDMARKS by the loader at the end of generate_capitals.py.
"""

from _ealib import (
    rgb,
    INK,
    GOLD,
    GREY_TILE,
    IMPERIAL_YELLOW,
    RED_WALL,
    RUST_TILE,
    STONE,
    gate_tower,
    museum_box,
    pagoda,
    stadium_bowl,
    temple_hall,
)


def draw_nantong_museum(c, x, base):
    """Nantong Museum: china's first museum — two-storey colonnaded block in
    white stone with a chinese tiled hip roof, east-west fusion."""
    white = rgb(240, 238, 230)
    dark = rgb(192, 188, 178)
    roof = rgb(88, 90, 96)
    width = 16
    x0 = x - width // 2
    # two-storey colonnaded block — column grid over both floors
    c.fill_rect(x0, base - 8, x0 + width, base, white)
    c.line(x0, base - 8, x0 + width, base - 8, dark)
    c.line(x0, base - 4, x0 + width, base - 4, dark)
    for px in range(x0 + 1, x0 + width, 3):
        c.line(px, base - 8, px, base, dark)
    # chinese tiled hip roof — the fusion crown
    c.fill_poly([(x0 - 1, base - 8), (x0 + 1, base - 11), (x0 + width - 1, base - 11), (x0 + width + 1, base - 8)], roof)
    c.line(x0 - 1, base - 8, x0 + 1, base - 11, INK)
    c.line(x0 + width - 1, base - 11, x0 + width + 1, base - 8, INK)


def draw_langshan_temple(c, x, base):
    """Langshan Temple: the hilltop monastery over the yangtze — ochre halls
    climbing the hill, small pagoda crowning the summit."""
    ochre = rgb(200, 150, 90)
    dark = rgb(156, 110, 62)
    roof = rgb(88, 90, 96)
    hill = rgb(104, 130, 92)
    # the hill — green footing
    c.fill_poly([(x - 9, base), (x - 4, base - 4), (x + 4, base - 4), (x + 9, base)], hill)
    # climbing halls — three stepped ochre masses up the slope
    c.fill_rect(x - 6, base - 6, x - 2, base - 4, ochre)
    c.fill_poly([(x - 7, base - 6), (x - 4, base - 8), (x - 1, base - 6)], roof)
    c.fill_rect(x - 1, base - 7, x + 3, base - 4, ochre)
    c.fill_poly([(x - 2, base - 7), (x + 1, base - 9), (x + 4, base - 7)], roof)
    # the crowning pagoda — small three-tier spire at the summit
    c.fill_rect(x + 2, base - 11, x + 4, base - 9, ochre)
    c.fill_poly([(x + 1, base - 11), (x + 3, base - 13), (x + 5, base - 11)], roof)
    c.line(x + 3, base - 13, x + 3, base - 14, GOLD)


def draw_nantong_sports_exhibition_center(c, x, base):
    """Nantong Sports Exhibition Center: the modern riverside hall — long
    silver wave roof rolling over the arena mass, glass entry face."""
    silver = rgb(210, 214, 218)
    dark = rgb(164, 168, 174)
    glass = rgb(120, 170, 200)
    width = 22
    x0 = x - width // 2
    # arena mass — broad low block with glass entry face
    c.fill_rect(x0 + 2, base - 4, x0 + width - 2, base, glass)
    c.line(x0 + 2, base - 4, x0 + width - 2, base - 4, dark)
    for px in range(x0 + 3, x0 + width - 2, 3):
        c.line(px, base - 4, px, base, dark)
    # rolling silver wave roof — two undulating crests
    c.fill_ellipse(x0 + 7, base - 6, 5, 2, silver)
    c.fill_ellipse(x0 + width - 7, base - 6, 5, 2, silver)
    c.fill_rect(x0 + 2, base - 6, x0 + width - 2, base - 4, silver)
    c.line(x0 + 2, base - 7, x0 + width - 2, base - 7, dark)


def draw_wenfeng_pagoda(c, x, base):
    """Wenfeng Pagoda: multi-eaved pagoda — stacked storeys, flying roofs, finial
    mast."""
    pagoda(c, x, base, 6, 7, RED_WALL, RUST_TILE)


def draw_nantong_bell_tower(c, x, base):
    """Nantong Bell Tower: multi-tier tower on an arched brick base."""
    gate_tower(c, x, base, 7, 2)


BESPOKE = {
    "nantong": [
        ("nantong-museum", draw_nantong_museum, 20),
        ("langshan-temple", draw_langshan_temple, 56),
        ("nantong-sports-exhibition-center", draw_nantong_sports_exhibition_center, 94),
        ("wenfeng-pagoda", draw_wenfeng_pagoda, 130),
        ("nantong-bell-tower", draw_nantong_bell_tower, 162),
    ]
}
