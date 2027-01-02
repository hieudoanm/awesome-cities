"""Bespoke landmark portraits for jinhua — registered into
BESPOKE_LANDMARKS by the loader at the end of generate_capitals.py.
"""

from _ealib import (
    GREY_TILE, IMPERIAL_YELLOW, RED_WALL, STONE,
    museum_box, rgb, stadium_bowl, temple_hall,
    tower_block, GOLD, INK, WHITE_WALL,
    hip_roof, pagoda, shade,
)


def draw_bayong_tower(c, x, base):
    """Bayong Tower: Jinhua's poetic riverside tower — a high stone
    plinth, then stacked timber halls with flying double eaves."""
    stone = rgb(126, 120, 108)
    red = rgb(146, 54, 42)
    tile = rgb(76, 78, 74)
    # stepped stone base climbed from the Wu riverbank
    c.fill_rect(x - 8, base - 2, x + 8, base, stone)
    c.fill_rect(x - 6, base - 4, x + 6, base - 2, stone)
    c.line(x - 8, base - 2, x + 8, base - 2, rgb(88, 84, 76))
    # lower pavilion and upper tower, each with broad flying eaves
    c.fill_rect(x - 4, base - 7, x + 4, base - 4, red)
    hip_roof(c, x - 6, x + 6, base - 7, 2, tile)
    c.fill_rect(x - 3, base - 10, x + 3, base - 8, red)
    hip_roof(c, x - 5, x + 5, base - 10, 2, tile)
    c.line(x, base - 12, x, base - 13, INK)
    c.set(x, base - 14, GOLD)


def draw_jinhua_museum(c, x, base):
    """Jinhua Museum: a low Jiangnan cultural building — white walls,
    dark folded roof planes and a long glass entrance recess."""
    white = rgb(224, 222, 212)
    tile = rgb(82, 84, 80)
    glass = rgb(76, 136, 168)
    width = 18
    x0 = x - width // 2
    c.fill_rect(x0, base - 5, x0 + width, base, white)
    c.fill_rect(x0 + 3, base - 4, x0 + width - 3, base - 1, glass)
    c.fill_rect(x - 1, base - 3, x + 1, base, INK)
    # folded roof, like abstracted gables of the ancient city
    c.fill_poly([(x0 - 1, base - 5), (x - 4, base - 8), (x, base - 6), (x + 4, base - 9), (x0 + width + 1, base - 5)], tile)
    c.line(x0 - 1, base - 5, x0 + width + 1, base - 5, rgb(58, 60, 58))


def draw_jinhua_stadium(c, x, base):
    """Jinhua Stadium: municipal athletics oval — orange track, silver
    crescent canopy and four compact floodlight masts."""
    concrete = rgb(198, 194, 184)
    orange = rgb(188, 92, 44)
    white = rgb(228, 228, 222)
    dark = rgb(142, 138, 132)
    width = 26
    x0 = x - width // 2
    c.fill_rect(x0 + 2, base - 5, x0 + width - 2, base, concrete)
    c.fill_rect(x0 + 5, base - 3, x0 + width - 5, base - 2, orange)
    c.fill_poly([(x0 + 3, base - 7), (x, base - 9), (x0 + width - 3, base - 8), (x0 + width - 3, base - 6), (x0 + 3, base - 6)], white)
    c.line(x0 + 3, base - 7, x0 + width - 3, base - 8, dark)
    for fx in (x0 + 1, x0 + width - 1):
        c.line(fx, base, fx, base - 9, dark)
        c.set(fx, base - 10, GOLD)


def draw_jinhua_confucius_temple(c, x, base):
    """Jinhua Confucius Temple: the restored prefectural temple — red
    lattice doors, grey double-eaved dacheng hall on a white terrace."""
    red = rgb(150, 52, 40)
    tile = rgb(78, 80, 76)
    white = rgb(214, 210, 198)
    c.fill_rect(x - 8, base - 1, x + 8, base, white)
    c.fill_rect(x - 6, base - 7, x + 6, base - 1, red)
    for cx in range(x - 5, x + 6, 2):
        c.line(cx, base - 6, cx, base - 1, rgb(104, 40, 32))
    c.fill_rect(x - 1, base - 4, x + 1, base - 1, INK)
    hip_roof(c, x - 8, x + 8, base - 7, 2, tile)
    hip_roof(c, x - 5, x + 5, base - 9, 2, tile)
    c.set(x, base - 11, GOLD)


def draw_taiping_tianguo_palace(c, x, base):
    """Taiping Tianguo Prince Shi residence: the unique towering screen
    wall with its round dragon carving before the council hall."""
    brick = rgb(156, 140, 116)
    dark = rgb(104, 92, 76)
    tile = rgb(76, 78, 72)
    red = rgb(146, 54, 42)
    # huge independent zhaobi screen wall
    c.fill_rect(x - 9, base - 8, x - 1, base, brick)
    c.line(x - 9, base - 8, x - 1, base - 8, dark)
    hip_roof(c, x - 10, x, base - 8, 1, tile)
    # circular dragon medallion in its centre
    c.fill_circle(x - 5, base - 4, 2, rgb(96, 112, 108))
    c.set(x - 5, base - 4, GOLD)
    # long council hall glimpsed behind
    c.fill_rect(x + 2, base - 5, x + 10, base, red)
    hip_roof(c, x + 1, x + 11, base - 5, 2, tile)
    c.fill_rect(x + 5, base - 3, x + 6, base, INK)


BESPOKE = {
    "jinhua": [
        ("bayong-tower", draw_bayong_tower, 20),
        ("jinhua-museum", draw_jinhua_museum, 56),
        ("jinhua-stadium", draw_jinhua_stadium, 94),
        ("jinhua-confucius-temple", draw_jinhua_confucius_temple, 130),
        ("taiping-tianguo-palace", draw_taiping_tianguo_palace, 162),
    ]
}
