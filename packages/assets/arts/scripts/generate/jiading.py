"""Bespoke landmark portraits for Jiading."""

from generate.landmark_kit import INK, rgb, shade
from generate.east_asia_kit import chinese_pagoda, garden_pavilion, modern_museum, temple_hall

CITY_ID = "jiading"


def draw_fahua_pagoda(c, x, base):
    """Fahua Pagoda: seven-storey square brick pagoda with projecting dark eaves."""
    chinese_pagoda(c, x, base, tiers=7, body=rgb(162, 102, 65), roof=rgb(65, 83, 74), width=5, slim=0)


def draw_jiading_confucius_temple(c, x, base):
    """Jiading Confucius Temple: red Dacheng Hall with broad double eaves."""
    temple_hall(c, x, base, width=21, height=10, wall=rgb(171, 62, 43), roof=rgb(68, 96, 78), tiers=2)


def draw_qiuxiapu_garden(c, x, base):
    """Qiuxiapu Garden: white garden pavilion mirrored by a humpback bridge."""
    garden_pavilion(c, x, base, wall=rgb(198, 190, 168), roof=rgb(73, 99, 83), water=True)
    c.fill_circle(x + 11, base - 6, 3, rgb(58, 124, 76))


def draw_guyi_garden(c, x, base):
    """Guyi Garden: open Jiangnan pavilion with lattice posts and lotus pond."""
    garden_pavilion(c, x, base, wall=rgb(184, 154, 116), roof=rgb(64, 93, 80), water=True)
    c.fill_ellipse(x - 10, base - 1, 3, 1, rgb(58, 132, 82))
    c.set(x - 10, base - 3, rgb(218, 104, 134))


def draw_jiading_museum(c, x, base):
    """Jiading Museum: low stone cultural hall wrapped around a water court."""
    body = rgb(177, 172, 153)
    modern_museum(c, x, base, width=27, body=body, accent=rgb(82, 108, 112), mode="curved")
    c.line(x - 8, base - 1, x + 8, base - 1, rgb(43, 112, 156))


BESPOKE = {
    CITY_ID: [
        ("fahua-pagoda", draw_fahua_pagoda, 20),
        ("jiading-confucius-temple", draw_jiading_confucius_temple, 56),
        ("qiuxiapu-garden", draw_qiuxiapu_garden, 94),
        ("guyi-garden", draw_guyi_garden, 128),
        ("jiading-museum", draw_jiading_museum, 162),
    ]
}
