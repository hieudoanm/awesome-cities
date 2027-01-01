"""Bespoke landmark portraits for Jiangyin."""

from generate.landmark_kit import GOLD, INK, rgb, shade
from generate.east_asia_kit import cable_bridge, chinese_pagoda, courtyard_house, modern_museum

CITY_ID = "jiangyin"


def draw_jiangyin_yangtze_river_bridge(c, x, base):
    """Jiangyin Yangtze River Bridge: twin towers and a gracefully sagging suspension cable."""
    cable_bridge(c, x, base, width=32, deck=rgb(112, 126, 136), pylon=rgb(185, 184, 170), towers=2, suspension=True)


def draw_xingguo_pagoda(c, x, base):
    """Xingguo Pagoda: weathered brick pagoda with slightly irregular ancient tiers."""
    chinese_pagoda(c, x, base, tiers=6, body=rgb(151, 95, 62), roof=rgb(82, 88, 74), width=5, slim=0)
    c.line(x + 1, base - 36, x + 2, base - 39, INK)


def draw_xu_xiake_former_residence(c, x, base):
    """Xu Xiake Former Residence: whitewashed Jiangnan courtyard and dark tiled roofs."""
    courtyard_house(c, x, base, width=25, wall=rgb(204, 198, 180), roof=rgb(70, 84, 82), hall=True)
    c.fill_rect(x - 11, base - 7, x - 9, base - 5, INK)


def draw_huaxi_golden_tower(c, x, base):
    """Huaxi Golden Tower: gilded skyscraper-pagoda with stacked temple-like crowns."""
    gold = rgb(204, 156, 48)
    dark = shade(gold, 0.58)
    c.fill_rect(x - 5, base - 25, x + 5, base, gold)
    for yy in range(base - 22, base - 4, 5):
        c.line(x - 5, yy, x + 5, yy, dark)
    for y, hw in ((base - 25, 7), (base - 30, 5), (base - 34, 3)):
        c.fill_poly([(x - hw, y), (x, y - 3), (x + hw, y)], gold)
    c.line(x, base - 37, x, base - 40, GOLD)
    c.line(x - 5, base, x + 5, base, dark)


def draw_jiangyin_fortress_museum(c, x, base):
    """Jiangyin Fortress Museum: river-defense battery, stone bunker and cannon."""
    stone = rgb(145, 139, 119)
    modern_museum(c, x - 2, base, width=22, body=stone, accent=rgb(91, 98, 90), mode="slab")
    c.fill_rect(x + 6, base - 6, x + 11, base - 4, rgb(55, 60, 58))
    c.line(x + 9, base - 6, x + 16, base - 10, INK)
    c.fill_circle(x + 7, base - 3, 2, INK)


BESPOKE = {
    CITY_ID: [
        ("jiangyin-yangtze-river-bridge", draw_jiangyin_yangtze_river_bridge, 20),
        ("xingguo-pagoda", draw_xingguo_pagoda, 56),
        ("xu-xiake-former-residence", draw_xu_xiake_former_residence, 94),
        ("huaxi-golden-tower", draw_huaxi_golden_tower, 128),
        ("jiangyin-fortress-museum", draw_jiangyin_fortress_museum, 162),
    ]
}
