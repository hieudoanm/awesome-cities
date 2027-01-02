"""Bespoke landmark portraits for luliang — registered into
BESPOKE_LANDMARKS by the loader at the end of generate_capitals.py.
"""

from _ealib import (
    GOLD,
    GREY_TILE,
    RED_WALL,
    ancient_town,
    hip_roof,
    pagoda,
    rgb,
    temple_hall,
)


def draw_wenfeng_pagoda_luliang(c, x, base):
    """Fenyang Wenfeng Pagoda: the soaring brick pagoda — tall dense
    stacked eaves tapering to a long iron finial."""
    pagoda(c, x, base, 7, 7, rgb(164, 112, 78), rgb(94, 86, 78), taper=1)


def draw_qikou_old_town(c, x, base):
    """Qikou Old Town: Yellow River merchant houses stepping down the
    stone bank, dark roofs and courtyard walls."""
    ancient_town(c, x, base, 20)
    # river steps at the foot of the town
    c.fill_rect(x - 10, base, x + 10, base, rgb(126, 104, 78))
    c.line(x - 8, base - 1, x + 8, base - 1, rgb(176, 150, 108))


def draw_xuanzhong_temple(c, x, base):
    """Xuanzhong Temple: Pure Land Buddhism's mountain shrine — broad
    red hall beneath a dark double-eaved roof."""
    temple_hall(c, x, base, 14, rgb(150, 58, 42), GREY_TILE, roof_rise=4)
    hip_roof(c, x - 5, x + 5, base - 9, 2, GREY_TILE)


def draw_north_wudang_zhenwu(c, x, base):
    """North Wudang Mountain: the tiny Zhenwu shrine crowning a sharp
    granite summit."""
    rock = rgb(128, 118, 104)
    c.fill_poly([(x - 10, base), (x - 2, base - 8), (x + 1, base - 8), (x + 9, base)], rock)
    c.line(x - 6, base, x - 1, base - 8, rgb(96, 88, 78))
    temple_hall(c, x, base - 8, 6, RED_WALL, GREY_TILE, roof_rise=2, steps=False)


def draw_zetian_temple(c, x, base):
    """Zetian Temple: the Jin-dynasty sage-mother hall in Wu Zetian's
    home county — low timber body, sweeping tiled hip roof."""
    temple_hall(c, x, base, 15, rgb(178, 86, 54), rgb(108, 102, 92), roof_rise=3)


BESPOKE = {
    "luliang": [
        ("wenfeng-pagoda-luliang", draw_wenfeng_pagoda_luliang, 20),
        ("qikou-old-town", draw_qikou_old_town, 56),
        ("xuanzhong-temple", draw_xuanzhong_temple, 94),
        ("north-wudang-zhenwu-temple", draw_north_wudang_zhenwu, 130),
        ("zetian-temple", draw_zetian_temple, 162),
    ]
}
