"""Bespoke landmark portraits for Bishkek — one file per city so
parallel authoring never contends over the monolith.
"""

from generate.landmark_kit import GOLD, INK, rgb


CITY_ID = "bishkek"


def draw_ala_too(c, x, base):
    """Ala-Too Square Monument — Manas the Great: the epic horseman
    rearing on the tall granite pedestal, the hero of kyrgyz myth."""
    bronze = rgb(108, 96, 66)
    granite = rgb(190, 182, 170)
    dark = rgb(150, 142, 130)
    c.fill_rect(x - 2, base - 8, x + 2, base, granite)
    c.line(x - 2, base - 8, x - 2, base, dark)
    c.line(x + 2, base - 8, x + 2, base, dark)
    c.fill_rect(x - 3, base - 3, x + 3, base - 2, dark)
    c.fill_rect(x - 2, base - 9, x + 2, base - 8, granite)
    c.fill_poly([(x - 2, base - 9), (x + 2, base - 12), (x + 2, base - 10), (x - 1, base - 8)], bronze)
    c.line(x + 2, base - 11, x + 4, base - 13, bronze)
    c.line(x + 2, base - 10, x + 4, base - 11, bronze)
    c.fill_rect(x - 1, base - 14, x + 1, base - 11, bronze)
    c.set(x, base - 15, bronze)
    c.line(x + 1, base - 13, x + 2, base - 16, bronze)


def draw_bishkek_mosque(c, x, base):
    """Central Mosque of Bishkek: the great turkish-built mosque —
    white prayer hall, grand central dome, four ottoman minarets."""
    white = rgb(240, 238, 232)
    dark = rgb(194, 192, 186)
    gold = rgb(206, 168, 88)
    c.fill_rect(x - 9, base - 6, x + 9, base, white)
    c.line(x - 9, base - 6, x + 9, base - 6, dark)
    c.fill_ellipse(x, base - 6, 4, 3, gold)
    c.line(x, base - 9, x, base - 12, GOLD)
    c.fill_ellipse(x - 5, base - 6, 2, 1, white)
    c.fill_ellipse(x + 5, base - 6, 2, 1, white)
    for wx in range(x - 7, x + 8, 3):
        c.fill_rect(wx, base - 4, wx, base - 2, INK)
    for tx in (x - 11, x - 9, x + 9, x + 10):
        c.fill_rect(tx, base - 14, tx + 1, base, white)
        c.fill_rect(tx - 1, base - 10, tx + 2, base - 9, dark)
        c.fill_poly([(tx - 1, base - 14), (tx, base - 17), (tx + 2, base - 14)], rgb(100, 104, 112))
        c.line(tx, base - 17, tx, base - 19, GOLD)


def draw_philharmonic(c, x, base):
    """National Philharmonic Tower: the white concert hall — stepped
    facade, the tall campanile-like tower wing."""
    white = rgb(236, 234, 228)
    dark = rgb(190, 188, 182)
    width = 14
    x0 = x - width // 2
    c.fill_rect(x0, base - 7, x0 + width, base, white)
    c.line(x0, base - 7, x0 + width, base - 7, dark)
    for sx in range(x0 + 1, x0 + width - 2, 3):
        c.fill_rect(sx, base - 8, sx + 2, base - 7, white)
        c.line(sx, base - 8, sx + 2, base - 8, dark)
    c.fill_rect(x - 1, base - 4, x + 1, base, INK)
    tx = x0 + width + 2
    c.fill_rect(tx, base - 14, tx + 3, base, white)
    c.line(tx, base - 14, tx, base, dark)
    c.line(tx + 3, base - 14, tx + 3, base, dark)
    c.fill_rect(tx, base - 10, tx + 3, base - 9, INK)
    c.fill_poly([(tx - 1, base - 14), (tx + 1, base - 17), (tx + 4, base - 14)], rgb(100, 104, 112))


def draw_kurmanzhan(c, x, base):
    """Kurmanzhan Datka Statue: the queen of the south — the bronze
    woman in national dress standing tall on the white plinth, arms
    open in statesmanship."""
    bronze = rgb(108, 96, 66)
    white = rgb(234, 232, 226)
    dark = rgb(188, 186, 180)
    c.fill_rect(x - 2, base - 6, x + 2, base, white)
    c.line(x - 2, base - 6, x - 2, base, dark)
    c.fill_rect(x - 3, base - 2, x + 3, base - 1, dark)
    c.fill_rect(x - 2, base - 7, x + 2, base - 6, white)
    c.fill_poly([(x - 2, base - 7), (x - 1, base - 12), (x + 1, base - 12), (x + 2, base - 7)], bronze)
    c.set(x, base - 13, bronze)
    c.set(x, base - 14, bronze)
    c.line(x - 1, base - 11, x - 3, base - 10, bronze)
    c.line(x + 1, base - 11, x + 3, base - 10, bronze)


def draw_omurzakov(c, x, base):
    """Dolen Omurzakov Stadium: the national bowl — continuous ring,
    simple cantilevered main-stand roof."""
    concrete = rgb(198, 196, 190)
    dark = rgb(158, 156, 150)
    width = 26
    x0 = x - width // 2
    c.fill_rect(x0 + 2, base - 5, x0 + width - 2, base, concrete)
    c.fill_rect(x0 + 4, base - 7, x0 + width - 4, base - 5, rgb(94, 100, 110))
    c.line(x0 + 2, base - 2, x0 + width - 2, base - 2, dark)
    c.fill_rect(x - 6, base - 9, x + 6, base - 8, concrete)
    c.line(x - 6, base - 9, x + 6, base - 9, dark)


LANDMARKS = [
    ("ala-too-square-monument", draw_ala_too, 20),
    ("central-mosque-bishkek", draw_bishkek_mosque, 56),
    ("national-philharmonic-tower", draw_philharmonic, 94),
    ("kurmanzhan-datka-statue", draw_kurmanzhan, 130),
    ("dolen-omurzakov-stadium", draw_omurzakov, 162),
]
