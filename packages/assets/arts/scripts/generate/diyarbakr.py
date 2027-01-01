"""Bespoke landmark portraits for Diyarbakir — one file per city so parallel
authoring never contends over the monolith.
"""

from generate.landmark_kit import GOLD, INK, rgb


CITY_ID = "diyarbakr"


def draw_diyarbakir_walls(c, x, base):
    """Diyarbakir City Walls: the great black basalt fortifications —
    among the longest continuous walls in the world, dark volcanic
    stone banded with lighter courses, studded with towers."""
    basalt = rgb(88, 84, 82)
    dark = rgb(64, 60, 58)
    band = rgb(178, 164, 140)
    width = 20
    x0 = x - width // 2
    # the black basalt curtain — long and low
    c.fill_rect(x0, base - 6, x0 + width, base, basalt)
    c.line(x0, base - 6, x0 + width, base - 6, dark)
    # the light banding courses — the walls' signature striping
    c.line(x0, base - 3, x0 + width, base - 3, band)
    c.line(x0, base - 5, x0 + width, base - 5, band)
    # crenellation
    for cx in range(x0 + 1, x0 + width, 2):
        c.set(cx, base - 7, basalt)
    # flanking towers — banded like the curtain
    for tx in (x0 - 2, x0 + width):
        c.fill_rect(tx, base - 9, tx + 2, base, basalt)
        c.line(tx, base - 6, tx + 2, base - 6, band)
        c.line(tx, base - 8, tx + 2, base - 8, band)
        for cx in range(tx, tx + 3, 2):
            c.set(cx, base - 10, basalt)


def draw_grand_mosque_diyarbakir(c, x, base):
    """Grand Mosque of Diyarbakir — Ulu Cami: the seljuk courtyard
    mosque — banded black-and-cream stone arcades, long flat mass,
    small domes, the oldest mosque of anatolia."""
    cream = rgb(226, 216, 194)
    basalt = rgb(88, 84, 82)
    lead = rgb(110, 116, 124)
    width = 18
    x0 = x - width // 2
    # long low mass — flat seljuk profile
    c.fill_rect(x0, base - 6, x0 + width, base, cream)
    # banded facade — the black-and-cream horizontal striping
    for by in range(base - 5, base, 2):
        c.line(x0, by, x0 + width, by, basalt)
    # arched windows piercing the bands
    for wx in range(x0 + 2, x0 + width - 1, 4):
        c.fill_rect(wx, base - 3, wx, base - 1, INK)
    # small lead domes over the prayer hall
    for dx in range(x0 + 1, x0 + width - 1, 4):
        c.fill_ellipse(dx, base - 6, 1, 1, lead)


def draw_goat_tower(c, x, base):
    """Goat Tower — Keci Burcu: the oldest tower of the walls —
    a massive cylindrical basalt drum on the wall's edge above the
    tigris gorge."""
    basalt = rgb(88, 84, 82)
    dark = rgb(64, 60, 58)
    band = rgb(178, 164, 140)
    # the massive cylindrical drum
    c.fill_rect(x - 4, base - 10, x + 4, base, basalt)
    c.fill_ellipse(x, base - 10, 4, 1, basalt)
    c.line(x - 4, base - 10, x - 4, base, dark)
    c.line(x + 4, base - 10, x + 4, base, dark)
    # light banding courses
    c.line(x - 4, base - 4, x + 4, base - 4, band)
    c.line(x - 4, base - 7, x + 4, base - 7, band)
    # crenellated crown
    for cx in range(x - 3, x + 4, 2):
        c.set(cx, base - 12, basalt)


def draw_diyarbakir_stadium(c, x, base):
    """Diyarbakir Stadium: the anatolian bowl — continuous ring,
    sweeping white cantilevered roof."""
    white = rgb(228, 230, 232)
    dark = rgb(182, 186, 192)
    width = 26
    x0 = x - width // 2
    c.fill_rect(x0 + 2, base - 5, x0 + width - 2, base, rgb(96, 102, 112))
    c.fill_rect(x0 + 3, base - 4, x0 + width - 3, base, white)
    c.line(x0 + 3, base - 2, x0 + width - 3, base - 2, dark)
    c.fill_ellipse(x, base - 8, width // 2 - 1, 2, white)
    c.line(x0 + 2, base - 8, x0 + width - 2, base - 8, dark)


def draw_suluklu_han(c, x, base):
    """Suluklu Han Tower: the medrese caravanserai — vaulted stone inn,
    arched portal, courtyard domelets."""
    stone = rgb(208, 192, 162)
    dark = rgb(168, 152, 124)
    lead = rgb(110, 116, 124)
    width = 16
    x0 = x - width // 2
    c.fill_rect(x0, base - 5, x0 + width, base, stone)
    c.line(x0, base - 5, x0 + width, base - 5, dark)
    # domelets across the vault line
    for dx in range(x0 + 1, x0 + width - 1, 4):
        c.fill_ellipse(dx, base - 5, 1, 1, lead)
    # arched portal
    c.fill_rect(x - 1, base - 4, x + 1, base, INK)
    c.set(x - 1, base - 5, INK)
    c.set(x + 1, base - 5, INK)
    for wx in range(x0 + 2, x0 + width - 2, 5):
        c.fill_rect(wx, base - 3, wx, base - 1, INK)


LANDMARKS = [
    ("diyarbakir-city-walls", draw_diyarbakir_walls, 20),
    ("grand-mosque-of-diyarbakir", draw_grand_mosque_diyarbakir, 56),
    ("goat-tower-diyarbakir", draw_goat_tower, 94),
    ("diyarbakir-stadium", draw_diyarbakir_stadium, 130),
    ("suluklu-han-tower", draw_suluklu_han, 162),
]
