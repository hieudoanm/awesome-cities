"""Bespoke landmark portraits for Adana — one file per city so parallel
authoring never contends over the monolith.
"""

from generate.landmark_kit import GOLD, INK, rgb


CITY_ID = "adana"


def draw_sabanci_mosque(c, x, base):
    """Sabanci Merkez Mosque: the vast modern classical mosque — the
    huge ribbed central dome, half-domes cascading, six slender
    minarets rising over the seyhan."""
    white = rgb(240, 238, 232)
    dark = rgb(194, 192, 186)
    lead = rgb(110, 116, 124)
    c.fill_rect(x - 10, base - 6, x + 10, base, white)
    c.line(x - 10, base - 6, x + 10, base - 6, dark)
    # cascading half-domes
    c.fill_ellipse(x - 6, base - 6, 2, 2, lead)
    c.fill_ellipse(x + 6, base - 6, 2, 2, lead)
    # the huge ribbed central dome
    c.fill_rect(x - 4, base - 8, x + 4, base - 6, white)
    c.fill_ellipse(x, base - 8, 4, 3, lead)
    for rx in range(x - 3, x + 4, 2):
        c.line(rx, base - 8, rx, base - 11, dark)
    c.line(x, base - 11, x, base - 13, GOLD)
    for wx in range(x - 8, x + 9, 3):
        c.fill_rect(wx, base - 4, wx, base - 2, INK)
    # six slender minarets — four at the corners, two flanking
    for tx in (x - 12, x - 10, x + 10, x + 11):
        c.fill_rect(tx, base - 16, tx + 1, base, white)
        c.fill_rect(tx - 1, base - 12, tx + 2, base - 11, dark)
        c.fill_poly([(tx - 1, base - 16), (tx, base - 19), (tx + 2, base - 16)], lead)
        c.line(tx, base - 19, tx, base - 21, GOLD)


def draw_taskopru(c, x, base):
    """Taskopru — the Stone Bridge: the roman bridge over the seyhan,
    among the oldest bridges still in use — low stone arches spanning
    the river."""
    stone = rgb(200, 184, 156)
    dark = rgb(160, 146, 120)
    water = rgb(96, 132, 164)
    width = 26
    x0 = x - width // 2
    c.fill_rect(x0, base - 1, x0 + width, base, water)
    # deck
    c.fill_rect(x0, base - 5, x0 + width, base - 3, stone)
    c.line(x0, base - 5, x0 + width, base - 5, dark)
    # the roman arches — rounded spans between piers
    for ax in range(x0 + 1, x0 + width - 3, 5):
        # arch void cut into the water line
        c.fill_poly([(ax, base - 3), (ax + 1, base - 1), (ax + 2, base - 1), (ax + 3, base - 3)], water)
        c.fill_rect(ax, base - 3, ax, base - 1, stone)
    c.fill_rect(x0 + width - 2, base - 3, x0 + width - 1, base - 1, stone)
    # parapet
    for rx in range(x0, x0 + width, 4):
        c.set(rx, base - 6, dark)


def draw_great_clock_adana(c, x, base):
    """Great Clock Tower — Buyuk Saat: the tallest ottoman clock tower —
    square stone shaft rising in stages, belfry openings, pyramid cap."""
    stone = rgb(210, 196, 170)
    dark = rgb(168, 154, 130)
    # staged square shaft — broad base tapering upward
    c.fill_rect(x - 2, base - 4, x + 2, base, stone)
    c.fill_rect(x - 2, base - 9, x + 1, base - 4, stone)
    c.line(x - 2, base - 9, x - 2, base, dark)
    c.line(x + 1, base - 9, x + 1, base - 4, dark)
    # belfry stage — open arches
    c.fill_rect(x - 1, base - 12, x + 1, base - 9, stone)
    c.line(x, base - 11, x, base - 9, INK)
    # clock face
    c.fill_circle(x, base - 13, 1, INK)
    c.set(x, base - 13, stone)
    # pyramid cap
    c.fill_poly([(x - 2, base - 14), (x, base - 18), (x + 2, base - 14)], rgb(100, 104, 112))
    c.line(x, base - 18, x, base - 20, GOLD)


def draw_adana_museum(c, x, base):
    """Adana Museum: the archaeological collection — long low hall,
    hipped tile roof, deep colonnade."""
    cream = rgb(228, 218, 198)
    dark = rgb(184, 174, 154)
    terra = rgb(168, 98, 66)
    width = 18
    x0 = x - width // 2
    c.fill_rect(x0, base - 6, x0 + width, base, cream)
    for px in range(x0 + 1, x0 + width, 3):
        c.line(px, base - 4, px, base, dark)
    for wx in range(x0 + 2, x0 + width - 1, 4):
        c.fill_rect(wx, base - 4, wx + 1, base - 2, rgb(100, 128, 148))
    c.fill_poly([(x0 - 1, base - 6), (x0 + 3, base - 9), (x0 + width - 3, base - 9), (x0 + width + 1, base - 6)], terra)


def draw_new_adana_stadium(c, x, base):
    """New Adana Stadium: the modern bowl — continuous ring, sweeping
    white cantilevered roof."""
    white = rgb(228, 230, 232)
    dark = rgb(182, 186, 192)
    width = 26
    x0 = x - width // 2
    c.fill_rect(x0 + 2, base - 5, x0 + width - 2, base, rgb(96, 102, 112))
    c.fill_rect(x0 + 3, base - 4, x0 + width - 3, base, white)
    c.line(x0 + 3, base - 2, x0 + width - 3, base - 2, dark)
    c.fill_ellipse(x, base - 8, width // 2 - 1, 2, white)
    c.line(x0 + 2, base - 8, x0 + width - 2, base - 8, dark)


LANDMARKS = [
    ("sabanci-merkez-mosque", draw_sabanci_mosque, 20),
    ("taskopru-bridge", draw_taskopru, 56),
    ("great-clock-tower-adana", draw_great_clock_adana, 94),
    ("adana-museum", draw_adana_museum, 130),
    ("new-adana-stadium", draw_new_adana_stadium, 162),
]
