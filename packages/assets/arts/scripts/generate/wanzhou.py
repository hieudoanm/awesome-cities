"""Bespoke landmark portraits for Wanzhou."""

from generate.landmark_kit import GOLD, INK, rgb, shade
from generate.east_asia_kit import cable_bridge, city_wall, chinese_pagoda, modern_museum, temple_hall

CITY_ID = "wanzhou"


def draw_xishan_clock_tower(c, x, base):
    """Xishan Clock Tower: treaty-era riverside clock tower in pale masonry."""
    stone = rgb(196, 187, 160)
    dark = shade(stone, 0.55)
    c.fill_rect(x - 4, base - 24, x + 4, base, stone)
    c.fill_circle(x, base - 18, 3, rgb(238, 232, 204))
    c.set(x, base - 18, INK)
    c.fill_rect(x - 2, base - 5, x + 2, base, INK)
    c.fill_poly([(x - 5, base - 24), (x, base - 30), (x + 5, base - 24)], dark)
    c.line(x, base - 30, x, base - 33, GOLD)
    c.line(x - 4, base, x + 4, base, dark)


def draw_tianshengcheng_fortress_ruins(c, x, base):
    """Tianshengcheng Fortress: stone Song-dynasty walls striding over a rocky crag."""
    rock = rgb(113, 103, 82)
    c.fill_poly([(x - 14, base), (x - 8, base - 7), (x + 2, base - 10), (x + 12, base - 3), (x + 14, base)], rock)
    city_wall(c, x, base - 7, width=23, height=6, stone=rgb(147, 130, 99), gatehouse=False)
    c.fill_rect(x - 2, base - 14, x + 2, base - 11, INK)


def draw_chongqing_three_gorges_immigration_memorial(c, x, base):
    """Three Gorges Immigration Memorial: angular museum roof like a folded river valley."""
    body = rgb(171, 174, 160)
    c.fill_poly([(x - 14, base), (x - 12, base - 7), (x - 4, base - 13), (x + 7, base - 10),
                 (x + 14, base - 6), (x + 14, base)], body)
    c.line(x - 4, base - 13, x + 7, base - 10, rgb(77, 106, 118))
    for wx in range(x - 9, x + 10, 6):
        c.fill_rect(wx, base - 5, wx + 2, base - 2, INK)
    c.line(x - 14, base, x + 14, base, shade(body, 0.55))


def draw_ciyun_temple_wanzhou(c, x, base):
    """Ciyun Temple: red riverbank temple hall with a small pagoda above it."""
    temple_hall(c, x - 3, base, width=18, height=9, wall=rgb(164, 69, 48), roof=rgb(65, 97, 80), tiers=2)
    tx = x + 11
    for i in range(3):
        y = base - i * 6
        c.fill_rect(tx - 2, y - 3, tx + 2, y, rgb(150, 100, 66))
        c.fill_poly([(tx - 4, y - 3), (tx, y - 6), (tx + 4, y - 3)], rgb(65, 97, 80))


def draw_second_wanzhou_yangtze_river_bridge(c, x, base):
    """Second Wanzhou Yangtze River Bridge: high twin-pylon cable-stayed crossing."""
    cable_bridge(c, x, base, width=33, deck=rgb(116, 128, 138), pylon=rgb(185, 183, 168), towers=2)


BESPOKE = {
    CITY_ID: [
        ("xishan-clock-tower", draw_xishan_clock_tower, 20),
        ("tianshengcheng-fortress-ruins", draw_tianshengcheng_fortress_ruins, 56),
        ("chongqing-three-gorges-immigration-memorial", draw_chongqing_three_gorges_immigration_memorial, 94),
        ("ciyun-temple-wanzhou", draw_ciyun_temple_wanzhou, 128),
        ("second-wanzhou-yangtze-river-bridge", draw_second_wanzhou_yangtze_river_bridge, 162),
    ]
}
