"""Bespoke landmark portraits for Zhangjiagang."""

from generate.landmark_kit import GOLD, INK, rgb, shade
from generate.east_asia_kit import cable_bridge, chinese_pagoda, modern_museum, temple_hall

CITY_ID = "zhangjiagang"


def draw_lingfeng_tower_xiangshan(c, x, base):
    """Lingfeng Tower on Xiangshan: tall multi-eaved pagoda overlooking the Yangtze."""
    chinese_pagoda(c, x, base, tiers=7, body=rgb(163, 101, 63), roof=rgb(65, 94, 78), width=6, slim=1)
    c.fill_poly([(x - 13, base), (x - 8, base - 4), (x + 8, base - 4), (x + 13, base)], rgb(75, 122, 80))


def draw_xiangshan_temple_zhangjiagang(c, x, base):
    """Xiangshan Temple: thousand-year monastic hall beneath the hill's forest edge."""
    temple_hall(c, x, base, width=21, height=10, wall=rgb(166, 70, 48), roof=rgb(63, 96, 78), tiers=2)
    c.fill_circle(x - 12, base - 6, 4, rgb(54, 113, 69))
    c.fill_circle(x + 12, base - 6, 4, rgb(54, 113, 69))


def draw_dongdu_yuan_jianzhen_monument(c, x, base):
    """Dongdu Yuan Jianzhen monument: bronze monk before a stylized voyage sail."""
    bronze = rgb(76, 96, 70)
    stone = rgb(170, 166, 148)
    c.fill_rect(x - 5, base - 3, x + 5, base, stone)
    c.fill_poly([(x - 1, base - 3), (x - 2, base - 12), (x + 1, base - 15), (x + 2, base - 3)], bronze)
    c.set(x + 1, base - 16, bronze)
    c.line(x + 7, base, x + 7, base - 19, INK)
    c.fill_poly([(x + 7, base - 18), (x + 7, base - 7), (x + 1, base - 7)], rgb(224, 221, 204))
    c.line(x - 5, base, x + 8, base, shade(stone, 0.55))


def draw_zhangjiagang_museum(c, x, base):
    """Zhangjiagang Museum: curved riverfront cultural building with layered horizontal fins."""
    modern_museum(c, x, base, width=27, body=rgb(178, 177, 163), accent=rgb(75, 111, 132), mode="curved")
    c.fill_rect(x - 3, base - 10, x + 3, base - 8, rgb(75, 111, 132))


def draw_shanghai_suzhou_nantong_yangtze_river_bridge(c, x, base):
    """Shanghai-Suzhou-Nantong bridge: colossal twin-pylon road-rail cable-stayed span."""
    cable_bridge(c, x, base, width=34, deck=rgb(112, 126, 138), pylon=rgb(184, 182, 166), towers=2)
    c.line(x - 15, base - 6, x + 15, base - 6, rgb(82, 92, 100))
    for px in range(x - 12, x + 13, 6):
        c.set(px, base - 5, GOLD)


BESPOKE = {
    CITY_ID: [
        ("lingfeng-tower-xiangshan", draw_lingfeng_tower_xiangshan, 20),
        ("xiangshan-temple-zhangjiagang", draw_xiangshan_temple_zhangjiagang, 56),
        ("dongdu-yuan-jianzhen-monument", draw_dongdu_yuan_jianzhen_monument, 94),
        ("zhangjiagang-museum", draw_zhangjiagang_museum, 128),
        ("shanghai-suzhou-nantong-yangtze-river-bridge", draw_shanghai_suzhou_nantong_yangtze_river_bridge, 162),
    ]
}
