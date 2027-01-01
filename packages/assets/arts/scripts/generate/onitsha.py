"""Bespoke landmark portraits for Onitsha — one file per city so parallel
authoring never contends over the monolith.
"""

from generate.landmark_kit import GOLD, INK, rgb


CITY_ID = "onitsha"


def draw_main_market_gate(c, x, base):
    """Onitsha Main Market gate: the trading metropolis entrance — wide
    arched gateway, dense market hall roofs behind."""
    ochre = rgb(204, 160, 102)
    dark = rgb(162, 124, 74)
    iron = rgb(146, 126, 98)
    width = 20
    x0 = x - width // 2
    c.fill_rect(x0, base - 7, x0 + width, base, ochre)
    for by in range(base - 2, base - 7, -2):
        c.line(x0, by, x0 + width, by, dark)
    c.fill_rect(x - 2, base - 5, x + 2, base, rgb(62, 46, 32))
    c.fill_circle(x, base - 5, 2, rgb(62, 46, 32))
    # dense iron roofs behind — the vast market sprawl
    for gx in range(x0 + 1, x0 + width - 3, 4):
        c.fill_poly([(gx, base - 7), (gx + 2, base - 9), (gx + 4, base - 7)], iron)


def draw_holy_trinity_onitsha(c, x, base):
    """Holy Trinity Cathedral, Onitsha: the riverside anglican cathedral —
    white nave, single square tower."""
    white = rgb(238, 236, 230)
    dark = rgb(192, 190, 184)
    slate = rgb(100, 104, 112)
    c.fill_rect(x - 8, base - 8, x + 4, base, white)
    c.fill_poly([(x - 8, base - 8), (x - 2, base - 12), (x + 4, base - 8)], slate)
    for wx in range(x - 6, x + 3, 3):
        c.line(wx, base - 2, wx, base - 5, INK)
    tx = x + 7
    c.fill_rect(tx - 2, base - 13, tx + 2, base, white)
    c.line(tx - 2, base - 13, tx - 2, base, dark)
    c.fill_rect(tx - 1, base - 10, tx + 1, base - 8, INK)
    c.fill_poly([(tx - 3, base - 13), (tx, base - 17), (tx + 3, base - 13)], slate)
    c.line(tx, base - 17, tx, base - 19, GOLD)


def draw_onitsha_stadium(c, x, base):
    """Onitsha City Stadium: the modest bowl — continuous ring, simple
    cantilevered main-stand roof."""
    concrete = rgb(198, 196, 190)
    dark = rgb(158, 156, 150)
    width = 24
    x0 = x - width // 2
    c.fill_rect(x0 + 2, base - 5, x0 + width - 2, base, concrete)
    c.fill_rect(x0 + 4, base - 7, x0 + width - 4, base - 5, rgb(94, 100, 110))
    c.line(x0 + 2, base - 2, x0 + width - 2, base - 2, dark)
    c.fill_rect(x - 6, base - 10, x + 6, base - 9, concrete)
    c.line(x - 6, base - 10, x + 6, base - 10, dark)


def draw_niger_bridge(c, x, base):
    """Niger Bridge, Onitsha: the great river crossing — steel truss arch
    spans on concrete piers over the mile-wide Niger."""
    steel = rgb(150, 152, 158)
    dark = rgb(116, 118, 124)
    concrete = rgb(196, 194, 188)
    width = 36
    x0 = x - width // 2
    # deck
    c.fill_rect(x0, base - 4, x0 + width, base - 2, concrete)
    # the great truss arch — rises over the main channel
    for t10 in range(21):
        t = t10 / 20.0
        ax = x0 + 8 + int(round(t * 20))
        ay = int(round(base - 4 - 8 * (1 - (2 * t - 1) ** 2)))
        c.set(ax, ay, steel)
        # vertical ties down to the deck
        if t10 % 3 == 0:
            c.line(ax, ay, ax, base - 4, steel)
    # approach trusses — simple zigzag
    for i in range(2):
        for j in range(2):
            bx = x0 + i * 4 + (28 if j else 0) + (0 if j else 0)
    c.line(x0, base - 4, x0 + 8, base - 7, steel)
    c.line(x0 + 8, base - 7, x0 + 8, base - 4, steel)
    # concrete piers
    for px in range(x0 + 8, x0 + width, 10):
        c.fill_rect(px, base - 2, px + 1, base, concrete)


def draw_holy_trinity_basilica(c, x, base):
    """Basilica of the Most Holy Trinity: the catholic basilica — modern
    white mass, tall campanile, wide gable."""
    white = rgb(238, 238, 234)
    dark = rgb(192, 192, 188)
    slate = rgb(100, 104, 112)
    # wide gabled nave
    c.fill_rect(x - 8, base - 8, x + 5, base, white)
    c.fill_poly([(x - 8, base - 8), (x - 1, base - 13), (x + 5, base - 8)], slate)
    for wx in range(x - 6, x + 4, 3):
        c.line(wx, base - 2, wx, base - 5, INK)
    # tall campanile
    tx = x + 8
    c.fill_rect(tx - 1, base - 16, tx + 1, base, white)
    c.line(tx - 1, base - 16, tx - 1, base, dark)
    c.fill_rect(tx - 1, base - 13, tx + 1, base - 11, INK)
    c.fill_poly([(tx - 2, base - 16), (tx, base - 20), (tx + 2, base - 16)], slate)
    c.line(tx, base - 20, tx, base - 22, GOLD)


LANDMARKS = [
    ("onitsha-main-market-gate", draw_main_market_gate, 20),
    ("holy-trinity-cathedral-onitsha", draw_holy_trinity_onitsha, 56),
    ("onitsha-city-stadium", draw_onitsha_stadium, 94),
    ("niger-bridge-onitsha", draw_niger_bridge, 130),
    ("basilica-of-the-most-holy-trinity", draw_holy_trinity_basilica, 162),
]
