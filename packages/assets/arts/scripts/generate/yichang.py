"""Bespoke landmark portraits for yichang — registered into
BESPOKE_LANDMARKS by the loader at the end of generate_capitals.py.
"""

from _ealib import (
    GREY_TILE, IMPERIAL_YELLOW, RED_WALL, STONE,
    TEMPLE_GREEN, monument_column, museum_box, pagoda,
    stadium_bowl, temple_hall, GOLD, INK,
    hip_roof, rgb,
)


def draw_three_gorges_dam_monument(c, x, base):
    """Three Gorges Dam Monument: the sharp stainless triangular monolith
    at Tanziling, set before the stepped grey mass of the great dam."""
    steel = rgb(196, 202, 204)
    dark = rgb(128, 136, 140)
    concrete = rgb(154, 158, 158)
    # dam steps behind
    for i in range(3):
        c.fill_rect(x - 10 + i * 2, base - 2 - i, x + 10 - i * 2, base - i, concrete)
    # triangular monument, like a three-sided stainless sail
    c.fill_poly([(x - 3, base - 3), (x, base - 14), (x + 3, base - 3)], steel)
    c.line(x, base - 14, x + 3, base - 3, dark)
    c.fill_rect(x - 4, base - 3, x + 4, base, rgb(116, 112, 104))
    c.set(x, base - 15, GOLD)


def draw_natural_pagoda_yichang(c, x, base):
    """Natural Pagoda: Yichang's riverside Ming brick pagoda — seven grey
    octagonal storeys with dark eaves on a wooded bank."""
    brick = rgb(150, 128, 104)
    tile = rgb(66, 70, 68)
    green = rgb(64, 112, 64)
    # wooded riverbank plinth
    c.fill_poly([(x - 8, base), (x - 3, base - 2), (x + 7, base)], green)
    w = 6
    y = base
    for t in range(7):
        c.fill_rect(x - w // 2, y - 2, x + w // 2, y, brick)
        c.set(x, y - 1, INK)
        hip_roof(c, x - w // 2 - 1, x + w // 2 + 1, y - 2, 1, tile)
        y -= 4
        w = max(3, w - 1)
    c.line(x, y + 1, x, y - 3, tile)
    c.set(x, y - 4, GOLD)


def draw_yichang_stadium(c, x, base):
    """Yichang Olympic Sports Center Stadium: a broad riverside bowl with
    turquoise seating and a continuous wing-like white roof."""
    concrete = rgb(198, 194, 184)
    turquoise = rgb(52, 150, 158)
    white = rgb(228, 230, 228)
    dark = rgb(134, 134, 130)
    width = 27
    x0 = x - width // 2
    c.fill_rect(x0 + 2, base - 5, x0 + width - 2, base, concrete)
    c.fill_rect(x0 + 4, base - 4, x0 + width - 4, base - 2, turquoise)
    c.fill_ellipse(x, base - 7, 12, 3, white)
    # wing notch at the center
    c.fill_rect(x - 2, base - 9, x + 2, base - 7, concrete)
    c.line(x0 + 2, base - 7, x0 + width - 2, base - 7, dark)
    for fx in (x0 + 1, x0 + width - 1):
        c.line(fx, base, fx, base - 9, dark)


def draw_qu_yuan_temple(c, x, base):
    """Qu Yuan Temple: relocated Chu-style shrine facing the dam — white
    walls, red pillars and a six-column ceremonial archway of grey roofs."""
    white = rgb(226, 222, 206)
    red = rgb(150, 54, 40)
    tile = rgb(72, 76, 72)
    # six-column, three-opening memorial gate
    for px in range(x - 8, x + 9, 4):
        c.fill_rect(px, base - 7, px + 1, base, red)
    c.fill_rect(x - 9, base - 8, x + 9, base - 7, red)
    hip_roof(c, x - 10, x - 2, base - 8, 1, tile)
    hip_roof(c, x - 2, x + 2, base - 9, 2, tile)
    hip_roof(c, x + 2, x + 10, base - 8, 1, tile)
    # white main hall behind the central bay
    c.fill_rect(x - 4, base - 5, x + 4, base, white)
    c.fill_rect(x - 1, base - 3, x + 1, base, INK)


def draw_chinese_sturgeon_museum(c, x, base):
    """Chinese Sturgeon Museum: river conservation aquarium — a low blue
    glass hall with the giant sturgeon silhouette as its unmistakable sign."""
    blue = rgb(66, 136, 178)
    glass = rgb(100, 170, 198)
    concrete = rgb(194, 194, 184)
    fish = rgb(220, 226, 224)
    # low aquarium hall on the river island
    c.fill_rect(x - 9, base - 5, x + 9, base, concrete)
    c.fill_rect(x - 8, base - 4, x + 8, base - 2, glass)
    # giant sturgeon silhouette across the roof
    c.fill_poly([(x - 8, base - 6), (x - 2, base - 8), (x + 6, base - 7), (x + 8, base - 8), (x + 6, base - 6), (x - 2, base - 5)], fish)
    c.set(x + 5, base - 7, INK)
    # pointed snout and tail fin
    c.fill_poly([(x - 8, base - 6), (x - 11, base - 7), (x - 9, base - 5)], fish)
    c.fill_poly([(x + 7, base - 6), (x + 10, base - 9), (x + 10, base - 4)], fish)


BESPOKE = {
    "yichang": [
        ("three-gorges-dam-monument", draw_three_gorges_dam_monument, 20),
        ("natural-pagoda-yichang", draw_natural_pagoda_yichang, 56),
        ("yichang-stadium", draw_yichang_stadium, 94),
        ("qu-yuan-temple", draw_qu_yuan_temple, 130),
        ("chinese-sturgeon-museum", draw_chinese_sturgeon_museum, 162),
    ]
}
