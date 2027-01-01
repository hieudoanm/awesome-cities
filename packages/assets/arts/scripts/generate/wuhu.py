"""Bespoke landmark portraits for Wuhu."""

from generate.landmark_kit import GOLD, INK, rgb, shade
from generate.east_asia_kit import cable_bridge, chinese_pagoda, temple_hall
from generate.europe_kit import cathedral

CITY_ID = "wuhu"


def draw_zhongjiang_pagoda(c, x, base):
    """Zhongjiang Pagoda: octagonal five-storey river-navigation pagoda with flying eaves."""
    chinese_pagoda(c, x, base, tiers=5, body=rgb(157, 103, 68), roof=rgb(67, 86, 75), width=6, slim=1)
    for yy in range(base - 20, base - 3, 6):
        c.set(x - 2, yy, GOLD)
        c.set(x + 2, yy, GOLD)


def draw_guangji_temple_wuhu(c, x, base):
    """Guangji Temple: Tang-founded halls climbing the foot of Zheshan."""
    c.fill_poly([(x - 13, base), (x + 2, base - 5), (x + 13, base)], rgb(75, 119, 80))
    temple_hall(c, x - 4, base, width=18, height=9, wall=rgb(166, 72, 50), roof=rgb(64, 96, 80), tiers=2)
    temple_hall(c, x + 8, base - 2, width=9, height=5, wall=rgb(174, 82, 55), roof=rgb(64, 96, 80), tiers=1)


def draw_wuhu_catholic_church(c, x, base):
    """Wuhu Catholic Church: preserved Gothic twin-spire church from the treaty-port era."""
    cathedral(c, x, base, rgb(190, 173, 143), spires=2, height=16)


def draw_zhe_pagoda(c, x, base):
    """Zhe Pagoda: Northern Song brick pagoda rising through clear mist on Zheshan."""
    chinese_pagoda(c, x, base, tiers=7, body=rgb(143, 96, 64), roof=rgb(79, 88, 74), width=5, slim=0)
    c.fill_poly([(x - 13, base), (x - 8, base - 3), (x + 8, base - 3), (x + 13, base)], rgb(77, 120, 82))


def draw_wuhu_yangtze_river_bridge(c, x, base):
    """Wuhu Yangtze River Bridge: combined road-rail cable-stayed river crossing."""
    cable_bridge(c, x, base, width=33, deck=rgb(112, 126, 137), pylon=rgb(183, 181, 166), towers=2)
    c.line(x - 15, base - 6, x + 15, base - 6, rgb(83, 92, 100))


BESPOKE = {
    CITY_ID: [
        ("zhongjiang-pagoda", draw_zhongjiang_pagoda, 20),
        ("guangji-temple-wuhu", draw_guangji_temple_wuhu, 56),
        ("wuhu-catholic-church", draw_wuhu_catholic_church, 94),
        ("zhe-pagoda", draw_zhe_pagoda, 128),
        ("wuhu-yangtze-river-bridge", draw_wuhu_yangtze_river_bridge, 162),
    ]
}
