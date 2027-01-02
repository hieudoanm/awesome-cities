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
    """Bannu Stadium: the arid frontier ground — low earth-and-concrete banks,
    a small roofed central stand and bare hills beyond."""
    earth = rgb(188, 148, 98)
    concrete = rgb(190, 180, 158)
    dark = rgb(124, 96, 66)
    grass = rgb(82, 132, 70)
    hill = rgb(158, 128, 88)
    c.fill_poly([(x - 15, base - 1), (x - 8, base - 6), (x, base - 2), (x + 8, base - 7), (x + 15, base - 1)], hill)
    c.fill_ellipse(x, base - 2, 12, 4, earth)
    c.fill_rect(x - 9, base - 4, x + 9, base - 1, concrete)
    c.fill_rect(x - 7, base - 3, x + 7, base - 1, grass)
    c.fill_rect(x - 4, base - 7, x + 4, base - 5, concrete)
    c.fill_poly([(x - 5, base - 7), (x, base - 9), (x + 5, base - 7)], rgb(216, 206, 184))
    c.line(x - 5, base - 7, x + 5, base - 7, dark)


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
    """Bannu Church: the old garrison chapel — rough stone-and-brick nave,
    squat buttresses and a small open bellcote suited to the frontier fort town."""
    stone = rgb(182, 148, 104)
    brick = rgb(158, 90, 58)
    dark = rgb(108, 72, 48)
    slate = rgb(92, 88, 80)
    c.fill_rect(x - 5, base - 5, x + 5, base, stone)
    for bx in (x - 6, x + 5):
        c.fill_rect(bx, base - 4, bx + 1, base, brick)
    c.fill_poly([(x - 6, base - 5), (x, base - 9), (x + 6, base - 5)], slate)
    c.fill_rect(x - 1, base - 3, x + 1, base, INK)
    c.fill_rect(x - 2, base - 11, x + 2, base - 8, stone)
    c.set(x, base - 10, INK)
    c.fill_poly([(x - 3, base - 11), (x, base - 13), (x + 3, base - 11)], slate)
    c.line(x, base - 13, x, base - 15, GOLD)
    c.line(x - 1, base - 14, x + 1, base - 14, GOLD)
    c.line(x - 5, base - 5, x + 5, base - 5, dark)

LANDMARKS = [
    ("thal-gumbad-mosque", draw_thal_gumbad, 20),
    ("bannu-museum", draw_bannu_museum, 56),
    ("bannu-stadium", draw_bannu_stadium, 94),
    ("bannu-fort", draw_bannu_fort, 130),
    ("bannu-church", draw_bannu_church, 162),
]
