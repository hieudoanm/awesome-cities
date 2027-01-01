"""Bespoke landmark portraits for Qingyang."""

from generate.landmark_kit import GOLD, INK, rgb, shade
from generate.east_asia_kit import chinese_pagoda, cliff_grotto, gate_tower, memorial_column, modern_museum

CITY_ID = "qingyang"


def draw_north_grotto_temple(c, x, base):
    """North Grotto Temple: honeycomb of Buddhist niches carved into the sandstone cliff."""
    cliff_grotto(c, x, base, rock=rgb(176, 123, 78), niches=4)
    c.fill_rect(x - 2, base - 20, x + 2, base - 13, INK)
    c.set(x, base - 17, rgb(218, 174, 96))


def draw_zhouzu_mausoleum(c, x, base):
    """Zhouzu Mausoleum: ceremonial gate below a broad terraced burial mound."""
    earth = rgb(109, 128, 79)
    c.fill_poly([(x - 14, base), (x - 9, base - 7), (x + 9, base - 7), (x + 14, base)], earth)
    for yy in (base - 5, base - 3):
        c.line(x - 10, yy, x + 10, yy, shade(earth, 0.55))
    gate_tower(c, x, base - 6, width=11, wall=rgb(164, 70, 48), roof=rgb(64, 92, 76), tiers=1)


def draw_qingyang_museum(c, x, base):
    """Qingyang Museum: warm loess-colored modern museum with a deep entrance slit."""
    body = rgb(180, 148, 104)
    modern_museum(c, x, base, width=27, body=body, accent=rgb(96, 84, 62), mode="angular")
    c.fill_rect(x - 1, base - 8, x + 1, base, INK)


def draw_nanliang_revolutionary_memorial_hall(c, x, base):
    """Nanliang Revolutionary Memorial: red-star stele before long exhibition hall."""
    modern_museum(c, x, base, width=25, body=rgb(168, 162, 144), accent=rgb(170, 48, 40), mode="slab")
    memorial_column(c, x - 10, base, stone=rgb(168, 162, 144), height=20, star=True)


def draw_ningshou_temple_pagoda(c, x, base):
    """Ningshou Temple Pagoda: compact loess-brick pagoda with repeated narrow eaves."""
    chinese_pagoda(c, x, base, tiers=6, body=rgb(166, 110, 68), roof=rgb(91, 89, 72), width=5, slim=0)


BESPOKE = {
    CITY_ID: [
        ("north-grotto-temple", draw_north_grotto_temple, 20),
        ("zhouzu-mausoleum", draw_zhouzu_mausoleum, 56),
        ("qingyang-museum", draw_qingyang_museum, 94),
        ("nanliang-revolutionary-memorial-hall", draw_nanliang_revolutionary_memorial_hall, 128),
        ("ningshou-temple-pagoda", draw_ningshou_temple_pagoda, 162),
    ]
}
