"""Bespoke landmark portraits for zhengzhou — registered into
BESPOKE_LANDMARKS by the loader at the end of generate_capitals.py.
"""

from _ealib import (
    GREY_TILE,
    RED_WALL,
    STONE,
    hip_roof,
    museum_box,
    rgb,
    stadium_bowl,
    temple_hall,
)


def draw_erqi_memorial_tower(c, x, base):
    """Erqi Memorial Tower: zhengzhou's twin fused pagoda towers — paired white
    multi-eaved towers joined at the waist, red star atop."""
    body = rgb(230, 226, 216)
    roof = rgb(150, 60, 46)
    for ox in (-2, 2):
        y = base
        for _ in range(5):
            c.fill_rect(x + ox - 1, y - 1, x + ox + 1, y, body)
            hip_roof(c, x + ox - 2, x + ox + 2, y - 1, 1, roof, ridge=False)
            y -= 3
        c.set(x + ox, y - 1, rgb(200, 50, 40))


def draw_shaolin_monastery_pagoda(c, x, base):
    """Shaolin Pagoda Forest: the dense cluster of small brick-and-stone memorial
    stupas, each a monk's tomb, varied heights."""
    brick = rgb(170, 150, 122)
    dark = rgb(130, 112, 88)
    # cluster of small stupas at varied heights and widths
    data = [(-8, 3, 4), (-5, 4, 5), (-2, 3, 6), (1, 4, 4), (4, 3, 7), (7, 3, 3)]
    for dx, _w, h in data:
        c.fill_rect(x + dx - 1, base - h // 2 - 1, x + dx, base, brick)
        c.fill_poly(
            [
                (x + dx - 2, base - h // 2 - 1),
                (x + dx, base - h - 1),
                (x + dx + 1, base - h // 2 - 1),
            ],
            dark,
        )
        c.set(x + dx, base - h - 2, dark)


def draw_henan_museum(c, x, base):
    """Henan Museum: civic museum — bold horizontal slab, slit windows, plinth."""
    museum_box(c, x, base, 15, STONE, GREY_TILE, "pitch")


def draw_zhengzhou_stadium(c, x, base):
    """Zhengzhou Stadium: modern stadium ring — concrete tiers, roof shell,
    floodlight pylons."""
    stadium_bowl(c, x, base, 25, "full")


def draw_city_god_temple_zhengzhou(c, x, base):
    """City God Temple Zhengzhou: chinese temple hall — columned body under a heavy
    hip roof with lifted eaves."""
    temple_hall(c, x, base, 11, RED_WALL, GREY_TILE)


BESPOKE = {
    "zhengzhou": [
        ("erqi-memorial-tower", draw_erqi_memorial_tower, 20),
        ("shaolin-monastery-pagoda", draw_shaolin_monastery_pagoda, 56),
        ("henan-museum", draw_henan_museum, 94),
        ("zhengzhou-stadium", draw_zhengzhou_stadium, 130),
        ("city-god-temple-zhengzhou", draw_city_god_temple_zhengzhou, 162),
    ]
}
