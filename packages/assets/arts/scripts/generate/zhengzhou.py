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
    """Henan Museum: Zhengzhou's crowned-pyramid museum modeled on the Yuan
    observatory — ochre stepped mass with inverted funnel crown."""
    ochre = rgb(178, 138, 76)
    dark = rgb(112, 82, 48)
    glass = rgb(112, 166, 190)
    ink = rgb(32, 28, 26)
    # stepped pyramid body
    for level, (w, h) in enumerate([(24, 4), (19, 4), (14, 4), (9, 4)]):
        yy = base - level * 4
        c.fill_rect(x - w // 2, yy - h, x + w // 2, yy, ochre)
        c.line(x - w // 2, yy - h, x + w // 2, yy - h, dark)
    # vertical pale-blue light slot down the front
    c.fill_rect(x - 1, base - 16, x + 1, base - 2, glass)
    # inverted square-funnel crown
    c.fill_poly([(x - 4, base - 17), (x + 4, base - 17), (x + 7, base - 22), (x - 7, base - 22)], dark)
    c.fill_rect(x - 2, base - 2, x + 2, base, ink)

def draw_zhengzhou_stadium(c, x, base):
    """Zhengzhou Stadium: broad central-plains arena with copper-red seats and
    square pylons recalling bronze ritual vessels."""
    grey = rgb(164, 166, 158)
    copper = rgb(178, 86, 48)
    green = rgb(58, 132, 72)
    bronze = rgb(126, 96, 52)
    c.fill_ellipse(x, base - 5, 14, 6, grey)
    c.fill_ellipse(x, base - 5, 11, 4, copper)
    c.fill_ellipse(x, base - 5, 7, 2, green)
    c.fill_rect(x - 7, base - 5, x + 7, base - 3, green)
    for px in (x - 12, x + 12):
        c.fill_rect(px - 1, base - 14, px + 1, base - 7, bronze)
        c.fill_rect(px - 2, base - 15, px + 2, base - 13, bronze)

def draw_city_god_temple_zhengzhou(c, x, base):
    """City God Temple of Zhengzhou: dense old-city temple with red walls,
    guardian gate and layered grey opera-tower roofs."""
    red = rgb(154, 58, 42)
    tile = rgb(72, 72, 68)
    gold = rgb(216, 178, 74)
    ink = rgb(32, 28, 26)
    c.fill_rect(x - 10, base - 8, x + 10, base, red)
    c.fill_rect(x - 2, base - 5, x + 2, base, ink)
    c.fill_poly([(x - 13, base - 8), (x, base - 13), (x + 13, base - 8)], tile)
    # taller rear opera/gate tower creates the temple silhouette
    c.fill_rect(x - 4, base - 15, x + 4, base - 10, red)
    c.fill_poly([(x - 7, base - 15), (x, base - 19), (x + 7, base - 15)], tile)
    c.fill_rect(x - 2, base - 12, x + 2, base - 10, gold)
    c.set(x - 12, base - 9, tile)
    c.set(x + 12, base - 9, tile)

BESPOKE = {
    "zhengzhou": [
        ("erqi-memorial-tower", draw_erqi_memorial_tower, 20),
        ("shaolin-monastery-pagoda", draw_shaolin_monastery_pagoda, 56),
        ("henan-museum", draw_henan_museum, 94),
        ("zhengzhou-stadium", draw_zhengzhou_stadium, 130),
        ("city-god-temple-zhengzhou", draw_city_god_temple_zhengzhou, 162),
    ]
}
