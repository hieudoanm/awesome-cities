"""Bespoke landmark portraits for weifang — registered into
BESPOKE_LANDMARKS by the loader at the end of generate_capitals.py.
"""

from _ealib import (
    rgb,
    GREY_TILE,
    IMPERIAL_YELLOW,
    RED_WALL,
    STONE,
    ancient_town,
    museum_box,
    pagoda,
    stadium_bowl,
    temple_hall,
)


def draw_weifang_world_kite_museum(c, x, base):
    """Weifang World Kite Museum: civic museum — bold horizontal slab, slit
    windows, plinth."""
    museum_box(c, x, base, 16, rgb(167, 143, 131), rgb(150, 84, 66), "pitch")


def draw_shihu_garden(c, x, base):
    """Shihu Garden: the tiny northern Jiangnan garden — central pond,
    zigzag bridge, triple-eaved Sizhao waterside pavilion."""
    water = rgb(72, 118, 142)
    wood = rgb(134, 82, 52)
    roof = rgb(84, 88, 82)
    c.fill_rect(x - 11, base - 1, x + 11, base, water)
    # zigzag bridge crossing to the pavilion
    c.line(x - 10, base - 2, x - 5, base - 2, rgb(196, 188, 168))
    c.line(x - 5, base - 2, x - 1, base - 3, rgb(196, 188, 168))
    # Sizhao pavilion floating in the pond
    for px in (x - 2, x + 2):
        c.line(px, base, px, base - 4, wood)
    c.fill_rect(x - 4, base - 5, x + 4, base - 3, wood)
    c.fill_poly([(x - 5, base - 5), (x, base - 8), (x + 5, base - 5)], roof)
    c.fill_poly([(x - 3, base - 8), (x, base - 10), (x + 3, base - 8)], roof)
    c.set(x, base - 11, rgb(198, 154, 56))
    # low garden wall and rockery hint
    c.fill_rect(x + 6, base - 4, x + 10, base, rgb(216, 212, 198))
    c.fill_poly([(x - 10, base), (x - 8, base - 5), (x - 6, base)], rgb(132, 124, 108))


def draw_weifang_sports_center_stadium(c, x, base):
    """Weifang Sports Center Stadium: modern stadium ring — concrete tiers, roof
    shell, floodlight pylons."""
    stadium_bowl(c, x, base, 31, "partial", shell=rgb(205, 218, 216), band=rgb(55, 105, 170))


def draw_wenxing_pagoda(c, x, base):
    """Wenxing Pagoda: multi-eaved pagoda — stacked storeys, flying roofs, finial
    mast."""
    pagoda(c, x, base, 5, 8, RED_WALL, IMPERIAL_YELLOW)


def draw_weifang_confucius_temple(c, x, base):
    """Weifang Confucius Temple: chinese temple hall — columned body under a heavy
    hip roof with lifted eaves."""
    temple_hall(c, x, base, 13, rgb(189, 90, 61), rgb(118, 105, 112), roof_rise=3)


BESPOKE = {
    "weifang": [
        ("weifang-world-kite-museum", draw_weifang_world_kite_museum, 20),
        ("shihu-garden", draw_shihu_garden, 56),
        ("weifang-sports-center-stadium", draw_weifang_sports_center_stadium, 94),
        ("wenxing-pagoda", draw_wenxing_pagoda, 130),
        ("weifang-confucius-temple", draw_weifang_confucius_temple, 162),
    ]
}
