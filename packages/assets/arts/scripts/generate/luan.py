"""Bespoke landmark portraits for Lu'an."""

from generate.landmark_kit import GOLD, INK, rgb, shade
from generate.east_asia_kit import cable_bridge, chinese_pagoda, memorial_column, modern_museum

CITY_ID = "luan"


def draw_duobao_an_pagoda(c, x, base):
    """Duobao'an Pagoda: seven-storey hexagonal brick North Pagoda of old Lu'an."""
    chinese_pagoda(c, x, base, tiers=7, body=rgb(151, 98, 65), roof=rgb(80, 89, 74), width=5, slim=0)
    c.fill_rect(x - 7, base - 1, x + 7, base, rgb(122, 116, 100))


def draw_guanyin_temple_pagoda_lu_an(c, x, base):
    """Guanyin Temple Pagoda: Lu'an's slimmer pale South Pagoda."""
    chinese_pagoda(c, x, base, tiers=6, body=rgb(176, 137, 91), roof=rgb(84, 90, 76), width=4, slim=0)
    c.line(x, base - 31, x, base - 35, GOLD)


def draw_wanxi_museum(c, x, base):
    """Wanxi Museum: low regional-history galleries in warm Anhui stone."""
    modern_museum(c, x, base, width=27, body=rgb(180, 168, 142), accent=rgb(94, 104, 90), mode="slab")
    c.fill_rect(x - 4, base - 11, x + 4, base - 9, rgb(94, 104, 90))


def draw_dabieshan_revolutionary_history_memorial_hall(c, x, base):
    """Dabieshan Revolutionary memorial: monumental hall and red-star stele."""
    modern_museum(c, x, base, width=24, body=rgb(172, 166, 148), accent=rgb(154, 48, 42), mode="slab")
    memorial_column(c, x + 11, base, stone=rgb(172, 166, 148), height=19, star=True)


def draw_yunlu_bridge(c, x, base):
    """Yunlu Bridge: modern arch crossing from the city toward Moon Island."""
    cable_bridge(c, x, base, width=30, deck=rgb(125, 132, 136), pylon=rgb(196, 196, 184), arch=True)
    c.line(x - 12, base - 1, x + 12, base - 1, rgb(42, 108, 150))


BESPOKE = {
    CITY_ID: [
        ("duobao-an-pagoda", draw_duobao_an_pagoda, 20),
        ("guanyin-temple-pagoda-lu-an", draw_guanyin_temple_pagoda_lu_an, 56),
        ("wanxi-museum", draw_wanxi_museum, 94),
        ("dabieshan-revolutionary-history-memorial-hall", draw_dabieshan_revolutionary_history_memorial_hall, 128),
        ("yunlu-bridge", draw_yunlu_bridge, 162),
    ]
}
