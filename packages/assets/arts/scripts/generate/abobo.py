"""Bespoke landmark portraits for Abobo — one file per city so parallel
authoring never contends over the monolith.
"""

from generate.landmark_kit import GOLD, INK, paint_dome, rgb


CITY_ID = "abobo"


def draw_abobo_stadium(c, x, base):
    """Abobo Municipal Stadium: the commune bowl — continuous ring,
    cantilevered main-stand roof."""
    concrete = rgb(198, 196, 190)
    dark = rgb(158, 156, 150)
    width = 26
    x0 = x - width // 2
    c.fill_rect(x0 + 2, base - 5, x0 + width - 2, base, concrete)
    c.fill_rect(x0 + 4, base - 7, x0 + width - 4, base - 5, rgb(94, 100, 110))
    c.line(x0 + 2, base - 2, x0 + width - 2, base - 2, dark)
    c.fill_rect(x - 7, base - 10, x + 7, base - 9, concrete)
    c.line(x - 7, base - 10, x + 7, base - 10, dark)


def draw_abobo_central_mosque(c, x, base):
    """Abobo Central Mosque: the white mosque — central dome, twin
    minarets, wide prayer hall."""
    white = rgb(240, 238, 232)
    dark = rgb(194, 192, 186)
    green = rgb(66, 124, 92)
    c.fill_rect(x - 8, base - 5, x + 8, base, white)
    for ax in range(x - 6, x + 7, 3):
        c.fill_rect(ax, base - 3, ax + 1, base, rgb(84, 72, 58))
    paint_dome(c, x, base - 5, 3, white, dark)
    c.line(x, base - 8, x, base - 10, GOLD)
    for tx in (x - 10, x + 9):
        c.fill_rect(tx, base - 13, tx + 1, base, white)
        c.fill_rect(tx - 1, base - 9, tx + 2, base - 8, dark)
        c.fill_poly([(tx - 1, base - 13), (tx, base - 16), (tx + 2, base - 13)], green)
        c.line(tx, base - 16, tx, base - 18, GOLD)


def draw_st_jean_abobo(c, x, base):
    """St Jean Cathedral, Abobo: the modern catholic cathedral — sweeping
    gable, slim campanile."""
    white = rgb(238, 238, 234)
    dark = rgb(192, 192, 188)
    slate = rgb(100, 104, 112)
    c.fill_rect(x - 8, base - 8, x + 5, base, white)
    c.fill_poly([(x - 8, base - 8), (x - 1, base - 13), (x + 5, base - 8)], slate)
    for wx in range(x - 6, x + 4, 3):
        c.line(wx, base - 2, wx, base - 5, INK)
    tx = x + 8
    c.fill_rect(tx - 1, base - 15, tx + 1, base, white)
    c.line(tx - 1, base - 15, tx - 1, base, dark)
    c.fill_rect(tx - 1, base - 12, tx + 1, base - 10, INK)
    c.fill_poly([(tx - 2, base - 15), (tx, base - 19), (tx + 2, base - 15)], slate)
    c.line(tx, base - 19, tx, base - 21, GOLD)


def draw_abobo_market(c, x, base):
    """Abobo Market gate: the dense market entrance — arched gateway,
    iron trading roofs behind."""
    ochre = rgb(202, 158, 100)
    dark = rgb(160, 122, 72)
    iron = rgb(146, 126, 98)
    width = 18
    x0 = x - width // 2
    c.fill_rect(x0, base - 7, x0 + width, base, ochre)
    c.fill_rect(x - 1, base - 4, x + 1, base, rgb(62, 46, 32))
    c.fill_circle(x, base - 4, 1, rgb(62, 46, 32))
    for gx in range(x0 + 1, x0 + width - 3, 4):
        c.fill_poly([(gx, base - 7), (gx + 2, base - 9), (gx + 4, base - 7)], iron)


def draw_abobo_cultural_centre(c, x, base):
    """Abobo Cultural Centre: the modern community hall — white block,
    deep entry porch, wide low roof."""
    white = rgb(230, 228, 222)
    dark = rgb(186, 184, 178)
    terra = rgb(170, 100, 70)
    width = 16
    x0 = x - width // 2
    c.fill_rect(x0, base - 6, x0 + width, base, white)
    c.fill_rect(x - 2, base - 4, x + 2, base, rgb(76, 64, 50))
    c.fill_poly([(x0 - 1, base - 6), (x, base - 10), (x0 + width + 1, base - 6)], terra)
    c.line(x0 - 1, base - 6, x, base - 10, dark)


LANDMARKS = [
    ("abobo-municipal-stadium", draw_abobo_stadium, 20),
    ("abobo-central-mosque", draw_abobo_central_mosque, 56),
    ("st-jean-cathedral-abobo", draw_st_jean_abobo, 94),
    ("abobo-market-gate", draw_abobo_market, 130),
    ("abobo-cultural-centre", draw_abobo_cultural_centre, 162),
]
