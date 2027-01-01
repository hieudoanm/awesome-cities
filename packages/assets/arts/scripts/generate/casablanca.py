"""Bespoke landmark portraits for Casablanca — one file per city so
parallel authoring never contends over the monolith.
"""

from generate.landmark_kit import GOLD, INK, rgb


CITY_ID = "casablanca"


def draw_hassan_ii(c, x, base):
    """Hassan II Mosque: the Atlantic colossus — vast prayer hall with
    green tile roofs, and the world's tallest minaret rising sheer."""
    cream = rgb(226, 214, 188)
    dark = rgb(184, 172, 148)
    green = rgb(52, 122, 92)
    # vast prayer hall — wide horizontal mass
    c.fill_rect(x - 14, base - 6, x + 2, base, cream)
    # the green tile roofs — tiered Moroccan style
    c.fill_rect(x - 13, base - 8, x + 1, base - 6, green)
    c.fill_rect(x - 10, base - 10, x - 2, base - 8, green)
    c.line(x - 13, base - 8, x + 1, base - 8, rgb(38, 96, 72))
    # horseshoe arches along the frontage
    for ax in range(x - 12, x + 1, 3):
        c.fill_rect(ax, base - 3, ax + 1, base, rgb(90, 72, 52))
    # the great minaret — 200m sheer shaft
    tx = x + 7
    c.fill_rect(tx - 2, base - 26, tx + 2, base, cream)
    c.line(tx - 2, base - 26, tx - 2, base, dark)
    c.line(tx + 2, base - 26, tx + 2, base, dark)
    # carved balcony near the top
    c.fill_rect(tx - 3, base - 22, tx + 3, base - 21, dark)
    # green tiled cap + golden finial
    c.fill_rect(tx - 2, base - 29, tx + 2, base - 26, green)
    c.line(tx, base - 29, tx, base - 32, GOLD)
    c.set(tx, base - 30, GOLD)


def draw_casablanca_cathedral(c, x, base):
    """Sacré-Cœur of Casablanca: the white neo-gothic concrete cathedral —
    twin slim towers with open arcades, sharp gabled nave."""
    white = rgb(238, 236, 230)
    dark = rgb(192, 190, 184)
    slate = rgb(102, 106, 114)
    # twin slim towers
    for tx in (x - 8, x + 4):
        c.fill_rect(tx, base - 14, tx + 3, base, white)
        c.line(tx, base - 14, tx, base, dark)
        c.line(tx + 3, base - 14, tx + 3, base, dark)
        # open arcade belfry
        c.fill_rect(tx + 1, base - 12, tx + 2, base - 9, INK)
        c.fill_poly([(tx - 1, base - 14), (tx + 1, base - 19), (tx + 4, base - 14)], slate)
    # gabled nave between
    c.fill_rect(x - 5, base - 9, x + 4, base, white)
    c.fill_poly([(x - 5, base - 9), (x, base - 13), (x + 4, base - 9)], slate)
    c.fill_circle(x - 1, base - 6, 1, rgb(100, 130, 168))


def draw_old_medina_gate(c, x, base):
    """Old Medina Gate: the ochre bab — crenellated ramparts flanking the
    great horseshoe archway into the old city."""
    ochre = rgb(196, 152, 96)
    dark = rgb(156, 118, 70)
    width = 22
    x0 = x - width // 2
    # flanking ramparts
    c.fill_rect(x0, base - 8, x - 3, base, ochre)
    c.fill_rect(x + 3, base - 8, x0 + width, base, ochre)
    for cx in range(x0, x - 3, 2):
        c.set(cx, base - 9, ochre)
    for cx in range(x + 3, x0 + width, 2):
        c.set(cx, base - 9, ochre)
    # the great horseshoe arch — extended center block + opening
    c.fill_rect(x - 3, base - 10, x + 3, base, ochre)
    c.line(x - 3, base - 10, x + 3, base - 10, dark)
    # arch opening — keyhole shape
    c.fill_rect(x - 1, base - 5, x + 1, base, rgb(60, 46, 34))
    c.fill_circle(x, base - 5, 1, rgb(60, 46, 34))
    for cx in range(x - 3, x + 4, 2):
        c.set(cx, base - 11, ochre)


def draw_mohammed_v(c, x, base):
    """Stade Mohammed V: the classic bowl — continuous concrete ring,
    cantilevered roof over the main tribune."""
    concrete = rgb(198, 196, 190)
    dark = rgb(158, 156, 150)
    width = 28
    x0 = x - width // 2
    c.fill_rect(x0 + 2, base - 5, x0 + width - 2, base, concrete)
    c.fill_rect(x0 + 4, base - 7, x0 + width - 4, base - 5, rgb(94, 100, 110))
    c.line(x0 + 2, base - 2, x0 + width - 2, base - 2, dark)
    # main tribune roof
    c.fill_rect(x - 8, base - 10, x + 8, base - 9, concrete)
    c.line(x - 8, base - 10, x + 8, base - 10, dark)
    for px in (x - 6, x, x + 6):
        c.line(px, base - 9, px, base - 5, dark)


def draw_twin_center(c, x, base):
    """Twin Center: the mirrored towers — two identical white slabs with
    blue glass bands, joined at the podium."""
    white = rgb(232, 234, 236)
    dark = rgb(186, 190, 196)
    glass = rgb(100, 140, 170)
    # podium
    c.fill_rect(x - 10, base - 3, x + 10, base, white)
    c.line(x - 10, base - 3, x + 10, base - 3, dark)
    # twin slabs
    for tx in (x - 8, x + 3):
        c.fill_rect(tx, base - 20, tx + 5, base - 3, white)
        c.line(tx, base - 20, tx, base - 3, dark)
        c.line(tx + 5, base - 20, tx + 5, base - 3, dark)
        # blue glass bands
        for by in range(base - 6, base - 20, -3):
            c.fill_rect(tx + 1, by, tx + 4, by, glass)
        # slight setback cap
        c.fill_rect(tx + 1, base - 21, tx + 4, base - 20, white)


LANDMARKS = [
    ("hassan-ii-mosque", draw_hassan_ii, 20),
    ("casablanca-cathedral", draw_casablanca_cathedral, 56),
    ("old-medina-gate-casablanca", draw_old_medina_gate, 94),
    ("stade-mohammed-v", draw_mohammed_v, 130),
    ("twin-center-casablanca", draw_twin_center, 162),
]
