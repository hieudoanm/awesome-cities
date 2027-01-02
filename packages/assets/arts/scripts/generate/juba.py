"""Bespoke landmark portraits for Juba — one file per city so parallel
authoring never contends over the monolith.
"""

from generate.landmark_kit import GOLD, INK, paint_dome, rgb


CITY_ID = "juba"


def draw_juba_cathedral(c, x, base):
    """Juba Cathedral — St Theresa's: the great brick basilica of the
    white nile — twin towers, gabled nave, huge for the young nation."""
    brick = rgb(164, 96, 64)
    dark = rgb(128, 72, 48)
    slate = rgb(98, 102, 110)
    for tx in (x - 9, x + 4):
        c.fill_rect(tx, base - 12, tx + 4, base, brick)
        c.line(tx, base - 12, tx, base, dark)
        c.fill_rect(tx + 1, base - 9, tx + 2, base - 6, INK)
        c.fill_poly([(tx - 1, base - 12), (tx + 1, base - 15), (tx + 5, base - 12)], slate)
    c.fill_rect(x - 5, base - 9, x + 4, base, brick)
    c.fill_poly([(x - 5, base - 9), (x, base - 13), (x + 4, base - 9)], slate)
    c.fill_circle(x, base - 6, 1, rgb(100, 130, 168))
    c.fill_rect(x - 1, base - 3, x + 1, base, rgb(64, 48, 34))


def draw_juba_mosque(c, x, base):
    """Juba Grand Mosque: the green-domed central mosque — white prayer
    hall, large green dome, twin pencil minarets."""
    white = rgb(240, 238, 232)
    dark = rgb(194, 192, 186)
    green = rgb(74, 130, 86)
    c.fill_rect(x - 8, base - 6, x + 8, base, white)
    c.line(x - 8, base - 6, x + 8, base - 6, dark)
    paint_dome(c, x, base - 6, 4, green)
    for wx in range(x - 6, x + 7, 3):
        c.fill_rect(wx, base - 4, wx, base - 2, INK)
    for tx in (x - 10, x + 9):
        c.fill_rect(tx, base - 13, tx + 1, base, white)
        c.fill_rect(tx - 1, base - 9, tx + 2, base - 8, dark)
        c.fill_poly([(tx - 1, base - 13), (tx, base - 16), (tx + 2, base - 13)], green)


def draw_garang_mausoleum(c, x, base):
    """Dr John Garang Mausoleum: the founder's resting place — wide
    low ceremonial hall, sweeping canopy roof, flag court."""
    cream = rgb(230, 222, 204)
    dark = rgb(184, 176, 158)
    width = 22
    x0 = x - width // 2
    # wide low hall
    c.fill_rect(x0, base - 4, x0 + width, base, cream)
    c.fill_rect(x - 1, base - 3, x + 1, base, rgb(80, 64, 48))
    # sweeping canopy roof — broad shallow wings
    c.fill_poly([(x0 - 2, base - 4), (x, base - 8), (x0 + width + 2, base - 4), (x0 + width, base - 5), (x0, base - 5)], cream)
    c.line(x0 - 2, base - 4, x, base - 8, dark)
    c.line(x, base - 8, x0 + width + 2, base - 4, dark)
    # flag
    c.line(x0 + width + 3, base, x0 + width + 3, base - 8, rgb(110, 110, 110))
    c.fill_rect(x0 + width + 3, base - 8, x0 + width + 5, base - 7, rgb(200, 60, 50))


def draw_juba_stadium(c, x, base):
    """Juba National Stadium: south sudan's national ground — the single
    covered grandstand with its bright metal roof, open earth-and-concrete
    banks around, slender light poles."""
    concrete = rgb(206, 200, 190)
    dark = rgb(152, 148, 140)
    roof = rgb(200, 210, 218)
    green = rgb(90, 148, 88)
    width = 24
    x0 = x - width // 2
    c.fill_rect(x0 + 2, base - 3, x0 + width - 2, base, concrete)
    c.line(x0 + 2, base - 3, x0 + width - 2, base - 3, dark)
    c.fill_rect(x - 7, base - 2, x + 7, base, green)
    c.fill_rect(x - 5, base - 5, x + 5, base - 3, concrete)
    c.fill_rect(x - 6, base - 7, x + 6, base - 6, roof)
    c.line(x - 6, base - 7, x + 6, base - 7, dark)
    for cx in range(x - 5, x + 6, 4):
        c.line(cx, base - 6, cx, base - 5, dark)
    for fx in (x - 10, x + 10):
        c.line(fx, base - 2, fx, base - 9, dark)
        c.set(fx, base - 9, rgb(255, 240, 180))


def draw_juba_clock_tower(c, x, base):
    """Juba Clock Tower: the central roundabout clock — square stepped
    shaft, white clock faces, small pyramidal cap."""
    cream = rgb(232, 226, 212)
    dark = rgb(186, 180, 166)
    # stepped shaft
    c.fill_rect(x - 2, base - 3, x + 2, base, cream)
    c.fill_rect(x - 1, base - 10, x + 1, base - 3, cream)
    c.line(x - 1, base - 10, x - 1, base - 3, dark)
    c.line(x + 1, base - 10, x + 1, base - 3, dark)
    # clock face block
    c.fill_rect(x - 2, base - 13, x + 2, base - 10, cream)
    c.fill_circle(x, base - 11, 1, INK)
    c.set(x, base - 11, cream)
    # pyramidal cap
    c.fill_poly([(x - 2, base - 13), (x, base - 16), (x + 2, base - 13)], rgb(100, 104, 112))
    c.line(x, base - 16, x, base - 18, GOLD)


LANDMARKS = [
    ("juba-cathedral", draw_juba_cathedral, 20),
    ("juba-grand-mosque", draw_juba_mosque, 56),
    ("dr-john-garang-mausoleum", draw_garang_mausoleum, 94),
    ("juba-national-stadium", draw_juba_stadium, 130),
    ("juba-clock-tower", draw_juba_clock_tower, 162),
]
