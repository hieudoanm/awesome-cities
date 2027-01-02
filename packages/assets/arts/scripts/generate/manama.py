"""Bespoke landmark portraits for Manama — one file per city so parallel
authoring never contends over the monolith.
"""

from generate.landmark_kit import GOLD, INK, rgb


CITY_ID = "manama"


def draw_al_fateh_mosque(c, x, base):
    """Al-Fateh Grand Mosque: the great fiberglass dome — one of the
    largest in the world — over a vast prayer hall, twin minarets."""
    cream = rgb(238, 230, 210)
    dark = rgb(192, 184, 164)
    dome = rgb(168, 156, 136)
    width = 18
    x0 = x - width // 2
    c.fill_rect(x0, base - 6, x0 + width, base, cream)
    c.line(x0, base - 6, x0 + width, base - 6, dark)
    # the immense fiberglass dome — broad shallow saucer
    c.fill_rect(x - 4, base - 8, x + 4, base - 6, cream)
    c.fill_ellipse(x, base - 8, 5, 3, dome)
    c.line(x, base - 11, x, base - 13, GOLD)
    # arched colonnade
    for wx in range(x0 + 1, x0 + width - 1, 3):
        c.fill_rect(wx, base - 4, wx, base - 2, INK)
    for tx in (x0 - 1, x0 + width):
        c.fill_rect(tx, base - 14, tx + 1, base, cream)
        c.fill_rect(tx - 1, base - 10, tx + 2, base - 9, dark)
        c.fill_poly([(tx - 1, base - 14), (tx, base - 17), (tx + 2, base - 14)], rgb(100, 104, 112))


def draw_bahrain_museum(c, x, base):
    """Bahrain National Museum: the waterfront modernist museum —
    white sculptural masses, deep shadows, lagoon terrace."""
    white = rgb(240, 238, 232)
    dark = rgb(194, 192, 186)
    width = 18
    x0 = x - width // 2
    # stepped white masses — sculptural blockwork
    c.fill_rect(x0, base - 5, x0 + width, base, white)
    c.line(x0, base - 5, x0 + width, base - 5, dark)
    c.fill_rect(x0 + 4, base - 8, x0 + width - 3, base - 5, white)
    c.line(x0 + 4, base - 8, x0 + width - 3, base - 8, dark)
    # deep shadow voids — the recessed galleries
    c.fill_rect(x0 + 1, base - 3, x0 + 3, base, INK)
    c.fill_rect(x0 + width - 5, base - 7, x0 + width - 4, base - 5, INK)
    for wx in range(x0 + 5, x0 + width - 4, 4):
        c.fill_rect(wx, base - 4, wx + 1, base - 2, rgb(100, 128, 148))


def draw_bahrain_fort(c, x, base):
    """Bahrain Fort — Qal'at al-Bahrain: the ancient portuguese fort —
    the great excavated tell crowned by massive walls, drum towers —
    the dilmun capital."""
    stone = rgb(216, 196, 160)
    dark = rgb(174, 156, 122)
    # the tell — excavated mound layers
    c.fill_poly([(x - 11, base), (x - 6, base - 4), (x + 5, base - 4), (x + 10, base)], rgb(184, 166, 134))
    c.line(x - 9, base - 1, x + 9, base - 1, dark)
    # massive fort walls on the crest
    c.fill_rect(x - 7, base - 7, x + 6, base - 4, stone)
    c.line(x - 7, base - 7, x + 6, base - 7, dark)
    for cx in range(x - 6, x + 6, 2):
        c.set(cx, base - 8, stone)
    # drum towers
    for tx in (x - 8, x + 5):
        c.fill_rect(tx, base - 10, tx + 2, base - 4, stone)
        c.line(tx, base - 10, tx, base - 4, dark)
        for cx in range(tx, tx + 3, 2):
            c.set(cx, base - 11, stone)


def draw_bahrain_wtc(c, x, base):
    """Bahrain World Trade Center: the twin sail-shaped towers — curved
    glass wings leaning into the gulf wind, three skybridge wind
    turbines spinning between them."""
    glass = rgb(120, 158, 184)
    dark = rgb(92, 126, 150)
    # twin sail towers — curved tapering wings facing each other
    c.fill_poly([(x - 7, base), (x - 5, base - 16), (x - 3, base - 19), (x - 3, base)], glass)
    c.fill_poly([(x + 7, base), (x + 5, base - 16), (x + 3, base - 19), (x + 3, base)], glass)
    c.line(x - 7, base, x - 5, base - 16, dark)
    c.line(x - 5, base - 16, x - 3, base - 19, dark)
    c.line(x + 7, base, x + 5, base - 16, dark)
    c.line(x + 5, base - 16, x + 3, base - 19, dark)
    # three skybridge wind turbines between the sails
    for ty in (base - 15, base - 11, base - 7):
        c.line(x - 3, ty, x + 3, ty, dark)
        # turbine blades — small propeller at the span center
        c.set(x, ty - 1, rgb(220, 222, 226))
        c.set(x - 1, ty, rgb(220, 222, 226))
        c.set(x + 1, ty, rgb(220, 222, 226))


def draw_bahrain_stadium(c, x, base):
    """Bahrain National Stadium: the riffa landmark — the huge red-and-white
    sail-like roof sweeping over the main grandstand, steeply angled
    floodlight masts leaning over the bowl."""
    concrete = rgb(204, 200, 192)
    dark = rgb(148, 146, 140)
    red = rgb(196, 52, 40)
    white = rgb(238, 236, 230)
    green = rgb(90, 148, 88)
    width = 26
    x0 = x - width // 2
    # open bowl and pitch
    c.fill_rect(x0 + 2, base - 4, x0 + width - 2, base, concrete)
    c.fill_rect(x - 6, base - 3, x + 6, base - 1, green)
    c.line(x0 + 2, base - 2, x0 + width - 2, base - 2, dark)
    # the great sail roof — red-and-white striped canvas bellying upward
    for i in range(9):
        col = red if i % 2 == 0 else white
        c.fill_rect(x - 9 + i * 2, base - 9 - (2 if 2 <= i <= 5 else 1), x - 8 + i * 2, base - 6, col)
    c.line(x - 9, base - 6, x + 9, base - 6, dark)
    c.line(x - 9, base - 8, x + 9, base - 11, dark)
    # steeply angled floodlight masts
    for fx, lean in ((x - 12, -1), (x + 12, 1)):
        c.line(fx, base - 4, fx + lean * 2, base - 13, dark)
        c.fill_rect(fx + lean * 2 - 1, base - 15, fx + lean * 2 + 1, base - 13, white)
        c.set(fx + lean * 2, base - 14, rgb(255, 240, 180))


LANDMARKS = [
    ("al-fateh-grand-mosque", draw_al_fateh_mosque, 20),
    ("bahrain-national-museum", draw_bahrain_museum, 56),
    ("bahrain-fort", draw_bahrain_fort, 94),
    ("bahrain-world-trade-center", draw_bahrain_wtc, 130),
    ("bahrain-national-stadium", draw_bahrain_stadium, 162),
]
