"""Bespoke landmark portraits for wuzhong — registered into
BESPOKE_LANDMARKS by the loader at the end of generate_capitals.py.
"""

from _ealib import (
    GOLD,
    GREY_TILE,
    INK,
    RED_WALL,
    hip_roof,
    museum_box,
    rgb,
    temple_hall,
)


def draw_108_pagodas(c, x, base):
    """108 Pagodas: the Western Xia lamaist stupas arrayed in a great
    triangle of twelve rows on the Qingtong Gorge cliff."""
    white = rgb(232, 226, 208)
    shadow = rgb(176, 164, 142)
    # triangular field of tiny bottle-shaped stupas, widest at the base
    rows = [(0, 1), (3, 3), (6, 5), (9, 7)]
    for dy, count in rows:
        yy = base - 2 - dy // 2
        span = count - 1
        for i in range(count):
            px = x - span + i * 2
            c.line(px, yy, px, yy - 2, white)
            c.set(px, yy - 3, white)
            c.set(px + 1, yy - 1, shadow)
    c.fill_rect(x - 10, base - 1, x + 10, base, rgb(150, 126, 94))


def draw_tongxin_great_mosque(c, x, base):
    """Tongxin Great Mosque: Ningxia's Chinese-Islamic mosque — prayer
    hall on a high brick platform, sweeping timber roofs rather than a dome."""
    brick = rgb(150, 120, 88)
    c.fill_rect(x - 9, base - 3, x + 9, base, brick)
    c.fill_rect(x - 1, base - 2, x + 1, base, rgb(80, 62, 48))
    temple_hall(c, x, base - 3, 13, rgb(142, 78, 50), GREY_TILE, roof_rise=4, steps=False)
    hip_roof(c, x - 4, x + 4, base - 11, 2, GREY_TILE, ridge=False)


def draw_yellow_river_tower(c, x, base):
    """Yellow River Tower: Wuzhong's 108-meter antique-style tower —
    tall stacked eaves rising over the golden bank."""
    w = 10
    y = base
    body = rgb(168, 82, 52)
    roof = rgb(86, 88, 84)
    for tier in range(5):
        c.fill_rect(x - w // 2, y - 3, x + w // 2, y, body)
        c.set(x, y - 2, INK)
        hip_roof(c, x - w // 2 - 1, x + w // 2 + 1, y - 3, 2, roof, ridge=(tier == 4))
        y -= 5
        w -= 2
    c.line(x, y, x, y - 3, GOLD)


def draw_qingtongxia_dam(c, x, base):
    """Qingtongxia Dam: the Yellow River irrigation barrage — long low
    concrete wall and stepped spillway water."""
    concrete = rgb(176, 178, 172)
    water = rgb(92, 150, 180)
    c.fill_rect(x - 13, base - 6, x + 13, base, concrete)
    for bx in range(x - 10, x + 11, 5):
        c.fill_rect(bx, base - 4, bx + 1, base, water)
        c.line(bx + 1, base - 4, bx + 1, base, rgb(166, 206, 222))
    c.line(x - 13, base - 6, x + 13, base - 6, rgb(118, 122, 118))


def draw_wuzhong_museum(c, x, base):
    """Wuzhong Museum: the Yellow River Riverside culture hall — broad
    pale mass with a low wave-like roofline."""
    museum_box(c, x, base, 18, rgb(204, 190, 164), rgb(112, 104, 88), "curve")


BESPOKE = {
    "wuzhong": [
        ("108-pagodas", draw_108_pagodas, 20),
        ("tongxin-great-mosque", draw_tongxin_great_mosque, 56),
        ("yellow-river-tower", draw_yellow_river_tower, 94),
        ("qingtongxia-dam", draw_qingtongxia_dam, 130),
        ("wuzhong-museum", draw_wuzhong_museum, 162),
    ]
}
