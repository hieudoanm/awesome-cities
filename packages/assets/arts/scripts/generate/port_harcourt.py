"""Bespoke landmark portraits for Port Harcourt — one file per city so
parallel authoring never contends over the monolith.
"""

from generate.landmark_kit import GOLD, INK, rgb


CITY_ID = "port-harcourt"


def draw_ph_city_hall(c, x, base):
    """Port Harcourt City Hall: the modern civic block — white concrete,
    grid windows, small flag pediment."""
    white = rgb(232, 232, 228)
    dark = rgb(186, 186, 182)
    width = 18
    x0 = x - width // 2
    c.fill_rect(x0, base - 9, x0 + width, base, white)
    for gx in range(x0 + 2, x0 + width - 1, 3):
        for gy in range(base - 2, base - 8, -2):
            c.fill_rect(gx, gy, gx + 1, gy, rgb(100, 128, 148))
    c.line(x0, base - 9, x0 + width, base - 9, dark)
    c.line(x, base - 9, x, base - 12, dark)


def draw_corpus_christi(c, x, base):
    """Corpus Christi Cathedral, Port Harcourt: the red-brick modern
    cathedral — sweeping gable, tall slim campanile."""
    brick = rgb(158, 92, 64)
    dark = rgb(124, 70, 48)
    slate = rgb(98, 102, 110)
    # sweeping gable nave
    c.fill_rect(x - 8, base - 7, x + 5, base, brick)
    c.fill_poly([(x - 8, base - 7), (x - 1, base - 13), (x + 5, base - 7)], slate)
    for wx in range(x - 6, x + 4, 3):
        c.line(wx, base - 2, wx, base - 5, INK)
    # slim campanile
    tx = x + 8
    c.fill_rect(tx - 1, base - 15, tx + 1, base, brick)
    c.line(tx - 1, base - 15, tx - 1, base, dark)
    c.fill_rect(tx - 1, base - 12, tx + 1, base - 10, INK)
    c.fill_poly([(tx - 2, base - 15), (tx, base - 19), (tx + 2, base - 15)], slate)
    c.line(tx, base - 19, tx, base - 21, GOLD)


def draw_liberation_stadium(c, x, base):
    """Liberation Stadium: the garden-city bowl — continuous ring,
    cantilevered main-stand roof, floodlights."""
    concrete = rgb(198, 196, 190)
    dark = rgb(158, 156, 150)
    width = 26
    x0 = x - width // 2
    c.fill_rect(x0 + 2, base - 5, x0 + width - 2, base, concrete)
    c.fill_rect(x0 + 4, base - 7, x0 + width - 4, base - 5, rgb(94, 100, 110))
    c.line(x0 + 2, base - 2, x0 + width - 2, base - 2, dark)
    c.fill_rect(x - 7, base - 10, x + 7, base - 9, concrete)
    c.line(x - 7, base - 10, x + 7, base - 10, dark)


def draw_pleasure_park_tower(c, x, base):
    """Port Harcourt Pleasure Park tower: the amusement observation tower —
    slim white mast, circular viewing deck, red crown."""
    white = rgb(236, 236, 232)
    dark = rgb(190, 190, 186)
    red = rgb(190, 74, 56)
    # slim mast
    c.fill_rect(x - 1, base - 16, x + 1, base, white)
    c.line(x - 1, base - 16, x - 1, base, dark)
    c.line(x + 1, base - 16, x + 1, base, dark)
    # circular viewing deck
    c.fill_rect(x - 3, base - 19, x + 3, base - 16, white)
    c.line(x - 3, base - 18, x + 3, base - 18, rgb(110, 146, 170))
    # red crown cap
    c.fill_poly([(x - 2, base - 19), (x, base - 22), (x + 2, base - 19)], red)


def draw_bonny_camp(c, x, base):
    """Bonny Camp Fort: the colonial river fort — whitewashed walls,
    corner watchtower, crenellated water gate."""
    white = rgb(236, 234, 228)
    dark = rgb(190, 188, 182)
    width = 20
    x0 = x - width // 2
    # whitewashed ramparts
    c.fill_rect(x0, base - 6, x0 + width, base, white)
    for cx in range(x0, x0 + width + 1, 2):
        c.set(cx, base - 7, white)
    c.line(x0, base - 6, x0 + width, base - 6, dark)
    # corner watchtower — taller
    c.fill_rect(x0 + width - 4, base - 10, x0 + width - 1, base - 6, white)
    c.line(x0 + width - 4, base - 10, x0 + width - 4, base - 6, dark)
    for cx in range(x0 + width - 4, x0 + width, 2):
        c.set(cx, base - 11, white)
    # water gate
    c.fill_rect(x - 1, base - 3, x + 1, base, rgb(70, 62, 52))


LANDMARKS = [
    ("port-harcourt-city-hall", draw_ph_city_hall, 20),
    ("corpus-christi-cathedral-port-harcourt", draw_corpus_christi, 56),
    ("liberation-stadium", draw_liberation_stadium, 94),
    ("port-harcourt-pleasure-park-tower", draw_pleasure_park_tower, 130),
    ("bonny-camp-fort", draw_bonny_camp, 162),
]
