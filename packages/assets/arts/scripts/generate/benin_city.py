"""Bespoke landmark portraits for Benin City — one file per city so
parallel authoring never contends over the monolith.
"""

from generate.landmark_kit import GOLD, INK, rgb


CITY_ID = "benin-city"


def draw_benin_museum(c, x, base):
    """Benin City National Museum: the circular museum — round white drum,
    wide overhanging conical roof, bronze-age collection house."""
    white = rgb(232, 228, 218)
    dark = rgb(188, 184, 174)
    terra = rgb(168, 100, 68)
    # round drum
    c.fill_ellipse(x, base - 3, 8, 3, white)
    c.fill_rect(x - 8, base - 3, x + 8, base, white)
    c.line(x - 7, base - 2, x + 7, base - 2, rgb(110, 146, 170))
    # conical overhanging roof
    c.fill_poly([(x - 10, base - 5), (x, base - 11), (x + 10, base - 5)], terra)
    c.line(x - 10, base - 5, x, base - 11, dark)
    c.line(x, base - 11, x + 10, base - 5, dark)


def draw_emotan(c, x, base):
    """Emotan Statue: the market heroine — robed female figure with
    raised arm, on the tall plinth at the market crossroads."""
    bronze = rgb(120, 96, 62)
    dark = rgb(92, 72, 46)
    white = rgb(230, 228, 222)
    # tall plinth
    c.fill_rect(x - 2, base - 8, x + 2, base, white)
    c.line(x - 2, base - 8, x - 2, base, rgb(184, 182, 176))
    c.fill_rect(x - 3, base - 9, x + 3, base - 8, white)
    # robed figure — narrow silhouette
    c.fill_poly([(x - 1, base - 9), (x - 1, base - 14), (x, base - 15), (x + 1, base - 14), (x + 1, base - 9)], bronze)
    # head + headwrap
    c.set(x, base - 16, bronze)
    # raised arm
    c.line(x + 1, base - 13, x + 3, base - 15, bronze)


def draw_oba_palace(c, x, base):
    """Oba's Palace: the bronze-kingdom seat — long ochre walls, the
    audience hall with carved pillars and pitched roofs, ivory tusks."""
    ochre = rgb(196, 146, 90)
    dark = rgb(154, 110, 64)
    terra = rgb(168, 98, 66)
    width = 24
    x0 = x - width // 2
    # compound walls + audience hall mass
    c.fill_rect(x0, base - 6, x0 + width, base, ochre)
    # carved pillar rhythm
    for px in range(x0 + 1, x0 + width, 2):
        c.line(px, base - 4, px, base, dark)
    # pitched roofs — multiple parallel ridges
    c.fill_poly([(x0 - 1, base - 6), (x0 + 4, base - 10), (x0 + 10, base - 10), (x0 + 12, base - 6)], terra)
    c.fill_poly([(x0 + 11, base - 6), (x0 + 15, base - 10), (x0 + width - 4, base - 10), (x0 + width + 1, base - 6)], terra)
    # turret finials — the bronze-casting bird-and-tusk spires
    for fx in (x0 + 4, x0 + 10, x0 + 15):
        c.line(fx, base - 10, fx, base - 12, GOLD)


def draw_ogbemudia(c, x, base):
    """Samuel Ogbemudia Stadium: the rebuilt Edo bowl — green seat tiers and a deep cantilevered main-stand canopy"""
    concrete = rgb(194, 190, 178)
    seat = rgb(54, 120, 70)
    shell = rgb(226, 224, 214)
    accent = rgb(34, 132, 70)
    dark = rgb(118, 122, 126)
    width = 26
    x0 = x - width // 2
    # stepped concrete bowl and colored seat tiers
    c.fill_rect(x0 + 1, base - 5, x0 + width - 1, base, concrete)
    c.fill_rect(x0 + 3, base - 7, x0 + width - 3, base - 5, seat)
    c.line(x0 + 2, base - 2, x0 + width - 2, base - 2, dark)
    c.line(x0 + 4, base - 4, x0 + width - 4, base - 4, dark)
    # deep cantilevered roof over the main grandstand
    c.fill_poly([(x0 + 3, base - 7), (x0 + width // 2 + 3, base - 11), (x0 + width - 2, base - 8), (x0 + width - 3, base - 7)], shell)
    c.line(x0 + 3, base - 7, x0 + width // 2 + 3, base - 11, dark)
    # identity stripe in the stadium livery
    c.line(x0 + 2, base - 6, x0 + width - 2, base - 6, accent)


def draw_holy_cross_benin(c, x, base):
    """Holy Cross Cathedral, Benin City: the cream gothic cathedral —
    twin towers, lanceted nave."""
    cream = rgb(236, 226, 204)
    dark = rgb(190, 180, 158)
    slate = rgb(100, 104, 112)
    for tx in (x - 8, x + 4):
        c.fill_rect(tx, base - 12, tx + 3, base, cream)
        c.line(tx, base - 12, tx, base, dark)
        c.fill_rect(tx + 1, base - 9, tx + 2, base - 7, INK)
        c.fill_poly([(tx - 1, base - 12), (tx + 1, base - 16), (tx + 4, base - 12)], slate)
    c.fill_rect(x - 5, base - 9, x + 4, base, cream)
    c.fill_poly([(x - 5, base - 9), (x, base - 12), (x + 4, base - 9)], slate)
    c.fill_circle(x, base - 6, 1, rgb(100, 130, 168))
    c.fill_rect(x - 1, base - 3, x + 1, base, rgb(70, 58, 44))


LANDMARKS = [
    ("benin-city-national-museum", draw_benin_museum, 20),
    ("emotan-statue", draw_emotan, 56),
    ("oba-palace-benin", draw_oba_palace, 94),
    ("samuel-ogbemudia-stadium", draw_ogbemudia, 130),
    ("holy-cross-cathedral-benin", draw_holy_cross_benin, 162),
]
