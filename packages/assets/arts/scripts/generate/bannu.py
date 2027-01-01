"""Bespoke landmark portraits for Bannu — one file per city so parallel
authoring never contends over the monolith.
"""

from generate.landmark_kit import GOLD, INK, rgb


CITY_ID = "bannu"


def draw_thal_gumbad(c, x, base):
    """Thal Gumbad Mosque: the frontier dome mosque — broad prayer hall,
    leaded central dome, single square-shaft minaret."""
    cream = rgb(230, 220, 198)
    dark = rgb(184, 174, 154)
    lead = rgb(110, 116, 124)
    width = 14
    x0 = x - width // 2
    c.fill_rect(x0, base - 5, x0 + width, base, cream)
    c.line(x0, base - 5, x0 + width, base - 5, dark)
    c.fill_rect(x - 2, base - 7, x + 2, base - 5, cream)
    c.fill_ellipse(x, base - 7, 2, 2, lead)
    c.line(x, base - 9, x, base - 11, GOLD)
    for wx in range(x0 + 2, x0 + width - 1, 4):
        c.fill_rect(wx, base - 3, wx, base - 1, INK)
    tx = x0 + width + 1
    c.fill_rect(tx, base - 11, tx + 2, base, cream)
    c.line(tx, base - 11, tx, base, dark)
    c.fill_rect(tx - 1, base - 8, tx + 3, base - 7, dark)
    c.fill_ellipse(tx + 1, base - 11, 1, 1, lead)


def draw_bannu_museum(c, x, base):
    """Bannu Museum: the frontier archaeology hall — stone mass, arched
    entry, hipped roof."""
    stone = rgb(216, 200, 172)
    dark = rgb(174, 160, 134)
    terra = rgb(168, 98, 66)
    width = 14
    x0 = x - width // 2
    c.fill_rect(x0, base - 5, x0 + width, base, stone)
    c.fill_rect(x - 1, base - 3, x + 1, base, INK)
    for wx in range(x0 + 2, x0 + width - 2, 4):
        c.fill_rect(wx, base - 3, wx, base - 1, INK)
    c.fill_poly([(x0 - 1, base - 5), (x0 + 3, base - 8), (x0 + width - 3, base - 8), (x0 + width + 1, base - 5)], terra)


def draw_bannu_stadium(c, x, base):
    """Bannu Stadium: the frontier bowl — continuous ring, sweeping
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


def draw_bannu_fort(c, x, base):
    """Bannu Fort — the Dhuleep Singh fort: mud-brick walls, drum
    towers, the sikh-built frontier garrison."""
    mud = rgb(196, 160, 112)
    dark = rgb(158, 124, 84)
    width = 14
    x0 = x - width // 2
    c.fill_rect(x0, base - 5, x0 + width, base, mud)
    c.line(x0, base - 5, x0 + width, base - 5, dark)
    for cx in range(x0 + 1, x0 + width, 2):
        c.set(cx, base - 6, mud)
    for tx in (x0 - 1, x0 + width - 2):
        c.fill_rect(tx, base - 8, tx + 2, base, mud)
        c.line(tx, base - 8, tx, base, dark)
        for cx in range(tx, tx + 3, 2):
            c.set(cx, base - 9, mud)
    c.fill_rect(x - 1, base - 3, x + 1, base, INK)


def draw_bannu_church(c, x, base):
    """Bannu Church: the small garrison church — brick nave, lancet
    windows, bell gable."""
    brick = rgb(186, 112, 70)
    dark = rgb(148, 84, 50)
    c.fill_rect(x - 4, base - 5, x + 4, base, brick)
    c.line(x - 4, base - 5, x + 4, base - 5, dark)
    c.fill_poly([(x - 4, base - 5), (x, base - 8), (x + 4, base - 5)], rgb(150, 92, 62))
    for wx in (x - 2, x + 1):
        c.fill_rect(wx, base - 3, wx, base - 1, INK)
        c.set(wx, base - 4, INK)
    c.fill_rect(x - 1, base - 9, x + 1, base - 8, brick)
    c.set(x, base - 9, INK)
    c.line(x, base - 9, x, base - 12, GOLD)
    c.line(x - 1, base - 11, x + 1, base - 11, GOLD)


LANDMARKS = [
    ("thal-gumbad-mosque", draw_thal_gumbad, 20),
    ("bannu-museum", draw_bannu_museum, 56),
    ("bannu-stadium", draw_bannu_stadium, 94),
    ("bannu-fort", draw_bannu_fort, 130),
    ("bannu-church", draw_bannu_church, 162),
]
