"""Bespoke landmark portraits for Malabo — one file per city so parallel
authoring never contends over the monolith.
"""

from generate.landmark_kit import GOLD, INK, paint_dome, rgb


CITY_ID = "malabo"


def draw_malabo_cathedral(c, x, base):
    """Malabo Cathedral — Santa Isabel: the spanish gothic cathedral of
    bioko — twin towers, cream stone."""
    cream = rgb(232, 224, 204)
    dark = rgb(186, 178, 158)
    slate = rgb(96, 100, 108)
    for tx in (x - 8, x + 4):
        c.fill_rect(tx, base - 11, tx + 3, base, cream)
        c.line(tx, base - 11, tx, base, dark)
        c.fill_rect(tx + 1, base - 8, tx + 2, base - 6, INK)
        c.fill_poly([(tx - 1, base - 11), (tx + 1, base - 14), (tx + 4, base - 11)], slate)
    c.fill_rect(x - 5, base - 8, x + 4, base, cream)
    c.fill_poly([(x - 5, base - 8), (x, base - 12), (x + 4, base - 8)], slate)
    c.fill_circle(x, base - 5, 1, rgb(100, 130, 168))
    c.fill_rect(x - 1, base - 2, x + 1, base, rgb(64, 48, 34))


def draw_malabo_mosque(c, x, base):
    """Malabo Grand Mosque: the green-domed grand mosque — white prayer
    hall, pencil minaret."""
    white = rgb(240, 238, 232)
    dark = rgb(194, 192, 186)
    green = rgb(74, 130, 86)
    c.fill_rect(x - 7, base - 5, x + 7, base, white)
    c.line(x - 7, base - 5, x + 7, base - 5, dark)
    paint_dome(c, x, base - 5, 3, green)
    for wx in range(x - 5, x + 6, 3):
        c.fill_rect(wx, base - 3, wx, base - 1, INK)
    tx = x + 9
    c.fill_rect(tx, base - 11, tx + 1, base, white)
    c.fill_rect(tx - 1, base - 8, tx + 2, base - 7, dark)
    c.fill_poly([(tx - 1, base - 11), (tx, base - 14), (tx + 2, base - 11)], green)


def draw_estadio_malabo(c, x, base):
    """Estadio de Malabo: the island bowl — continuous ring, simple
    cantilevered main-stand roof."""
    concrete = rgb(198, 196, 190)
    dark = rgb(158, 156, 150)
    width = 24
    x0 = x - width // 2
    c.fill_rect(x0 + 2, base - 5, x0 + width - 2, base, concrete)
    c.fill_rect(x0 + 4, base - 7, x0 + width - 4, base - 5, rgb(94, 100, 110))
    c.line(x0 + 2, base - 2, x0 + width - 2, base - 2, dark)
    c.fill_rect(x - 6, base - 9, x + 6, base - 8, concrete)
    c.line(x - 6, base - 9, x + 6, base - 9, dark)


def draw_la_paz_tower(c, x, base):
    """La Paz Tower, Malabo: the modern tower — curved glass slab,
    stepped crown."""
    glass = rgb(110, 146, 170)
    dark = rgb(90, 120, 142)
    white = rgb(230, 230, 226)
    c.fill_poly([(x - 4, base), (x - 5, base - 9), (x - 3, base - 18), (x + 3, base - 18), (x + 5, base - 9), (x + 4, base)], glass)
    c.line(x - 4, base, x - 5, base - 9, dark)
    c.line(x + 4, base, x + 5, base - 9, dark)
    for wy in range(base - 2, base - 17, -3):
        half = 4 if wy > base - 9 else 3
        c.line(x - half - 1, wy, x + half + 1, wy, dark)
    c.fill_rect(x - 2, base - 20, x + 2, base - 18, white)
    c.line(x - 2, base - 20, x + 2, base - 20, dark)


def draw_independence_malabo(c, x, base):
    """Independence Monument, Malabo: the liberation marker — tall white
    stele, stepped base."""
    white = rgb(234, 232, 226)
    dark = rgb(188, 186, 180)
    c.fill_rect(x - 5, base - 1, x + 5, base, white)
    c.fill_rect(x - 3, base - 3, x + 3, base - 1, white)
    c.fill_poly([(x - 2, base - 3), (x - 1, base - 14), (x + 1, base - 14), (x + 2, base - 3)], white)
    c.line(x - 2, base - 3, x - 1, base - 14, dark)
    c.line(x + 2, base - 3, x + 1, base - 14, dark)
    c.fill_poly([(x - 1, base - 14), (x, base - 17), (x + 1, base - 14)], GOLD)


LANDMARKS = [
    ("malabo-cathedral", draw_malabo_cathedral, 20),
    ("malabo-grand-mosque", draw_malabo_mosque, 56),
    ("estadio-de-malabo", draw_estadio_malabo, 94),
    ("la-paz-tower-malabo", draw_la_paz_tower, 130),
    ("independence-monument-malabo", draw_independence_malabo, 162),
]
