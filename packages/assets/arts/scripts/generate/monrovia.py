"""Bespoke landmark portraits for Monrovia — one file per city so parallel
authoring never contends over the monolith.
"""

from generate.landmark_kit import GOLD, INK, paint_dome, rgb


CITY_ID = "monrovia"


def draw_monrovia_cathedral(c, x, base):
    """Monrovia Cathedral — Sacred Heart: the white gothic revival —
    gabled nave, single tall spire at the corner."""
    white = rgb(238, 236, 230)
    dark = rgb(192, 190, 184)
    slate = rgb(100, 104, 112)
    # gabled nave
    c.fill_rect(x - 8, base - 8, x + 5, base, white)
    c.fill_poly([(x - 8, base - 8), (x - 1, base - 13), (x + 5, base - 8)], slate)
    for wx in range(x - 6, x + 4, 3):
        c.line(wx, base - 2, wx, base - 5, INK)
    # corner spire — tall slim
    tx = x + 8
    c.fill_rect(tx - 2, base - 13, tx + 2, base, white)
    c.line(tx - 2, base - 13, tx - 2, base, dark)
    c.fill_rect(tx - 1, base - 10, tx + 1, base - 8, INK)
    c.fill_poly([(tx - 3, base - 13), (tx, base - 20), (tx + 3, base - 13)], slate)
    c.line(tx, base - 20, tx, base - 22, GOLD)


def draw_providence_baptist(c, x, base):
    """Providence Baptist Church: the historic white clapboard church —
    steep gable, small tower with the founders' bell."""
    white = rgb(240, 238, 232)
    dark = rgb(194, 192, 186)
    slate = rgb(102, 106, 114)
    # clapboard nave — horizontal siding texture
    c.fill_rect(x - 7, base - 7, x + 5, base, white)
    for ly in range(base - 1, base - 7, -2):
        c.line(x - 7, ly, x + 5, ly, dark)
    c.fill_poly([(x - 7, base - 7), (x - 1, base - 12), (x + 5, base - 7)], slate)
    # small tower with open belfry
    tx = x - 8
    c.fill_rect(tx, base - 11, tx + 3, base, white)
    c.fill_rect(tx + 1, base - 10, tx + 2, base - 8, INK)
    c.fill_poly([(tx - 1, base - 11), (tx + 1, base - 15), (tx + 4, base - 11)], slate)
    c.line(tx + 1, base - 15, tx + 1, base - 17, GOLD)


def draw_monrovia_grand_mosque(c, x, base):
    """Monrovia Grand Mosque: the white mosque — central dome, twin
    minarets, wide arcaded frontage."""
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


def draw_tubman_stadium(c, x, base):
    """Antoinette Tubman Stadium: the Monrovia bowl — continuous concrete
    ring, cantilevered main-stand roof."""
    concrete = rgb(198, 196, 190)
    dark = rgb(158, 156, 150)
    width = 26
    x0 = x - width // 2
    c.fill_rect(x0 + 2, base - 5, x0 + width - 2, base, concrete)
    c.fill_rect(x0 + 4, base - 7, x0 + width - 4, base - 5, rgb(94, 100, 110))
    c.line(x0 + 2, base - 2, x0 + width - 2, base - 2, dark)
    c.fill_rect(x - 7, base - 10, x + 7, base - 9, concrete)
    c.line(x - 7, base - 10, x + 7, base - 10, dark)


def draw_executive_mansion(c, x, base):
    """Executive Mansion, Liberia: the white state house — columned
    portico, central pediment, long symmetric wings."""
    white = rgb(238, 236, 230)
    dark = rgb(192, 190, 184)
    slate = rgb(100, 104, 112)
    width = 22
    x0 = x - width // 2
    # symmetric wings
    c.fill_rect(x0, base - 7, x0 + width, base, white)
    for wx in range(x0 + 1, x0 + width - 1, 3):
        c.fill_rect(wx, base - 4, wx + 1, base - 2, rgb(100, 128, 148))
    # central portico — columns + pediment
    c.fill_rect(x - 4, base - 9, x + 4, base - 7, white)
    for cx in range(x - 3, x + 4, 2):
        c.line(cx, base - 7, cx, base - 1, dark)
    c.fill_poly([(x - 4, base - 9), (x, base - 12), (x + 4, base - 9)], slate)
    c.line(x - 4, base - 9, x, base - 12, dark)
    # rooftop flag
    c.line(x, base - 12, x, base - 15, dark)


LANDMARKS = [
    ("monrovia-cathedral", draw_monrovia_cathedral, 20),
    ("providence-baptist-church", draw_providence_baptist, 56),
    ("monrovia-grand-mosque", draw_monrovia_grand_mosque, 94),
    ("antoinette-tubman-stadium", draw_tubman_stadium, 130),
    ("executive-mansion-liberia", draw_executive_mansion, 162),
]
