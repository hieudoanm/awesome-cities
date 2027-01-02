"""Bespoke landmark portraits for Bissau — one file per city so parallel
authoring never contends over the monolith.
"""

from generate.landmark_kit import GOLD, INK, paint_dome, rgb


CITY_ID = "bissau"


def draw_bissau_cathedral(c, x, base):
    """Bissau Cathedral — Our Lady of Candelária: the cream colonial
    cathedral — twin square towers, triangular pediment, nave lancets."""
    cream = rgb(236, 226, 204)
    dark = rgb(190, 180, 158)
    slate = rgb(100, 104, 112)
    # twin square towers
    for tx in (x - 8, x + 4):
        c.fill_rect(tx, base - 12, tx + 3, base, cream)
        c.line(tx, base - 12, tx, base, dark)
        c.line(tx + 3, base - 12, tx + 3, base, dark)
        c.fill_rect(tx + 1, base - 9, tx + 2, base - 7, INK)
        c.fill_poly([(tx - 1, base - 12), (tx + 1, base - 15), (tx + 4, base - 12)], slate)
    # facade + pediment
    c.fill_rect(x - 5, base - 9, x + 4, base, cream)
    c.fill_poly([(x - 5, base - 9), (x, base - 13), (x + 4, base - 9)], slate)
    c.fill_circle(x, base - 6, 1, rgb(100, 130, 168))
    c.fill_rect(x - 1, base - 3, x + 1, base, rgb(70, 58, 44))


def draw_bissau_central_mosque(c, x, base):
    """Bissau Central Mosque: the white mosque — central dome, twin
    octagonal minarets, arch-colonnaded front."""
    white = rgb(240, 238, 232)
    dark = rgb(194, 192, 186)
    green = rgb(66, 124, 92)
    c.fill_rect(x - 8, base - 5, x + 8, base, white)
    for ax in range(x - 6, x + 7, 3):
        c.fill_rect(ax, base - 3, ax + 1, base, rgb(84, 72, 58))
    paint_dome(c, x, base - 5, 3, white, dark)
    c.line(x, base - 8, x, base - 10, GOLD)
    for tx in (x - 10, x + 9):
        c.fill_rect(tx, base - 12, tx + 1, base, white)
        c.fill_rect(tx - 1, base - 8, tx + 2, base - 7, dark)
        c.fill_poly([(tx - 1, base - 12), (tx, base - 15), (tx + 2, base - 12)], green)
        c.line(tx, base - 15, tx, base - 17, GOLD)


def draw_fortaleza_amura(c, x, base):
    """Fortaleza d'Amura: the colonial fortress — ochre-red walls,
    crenellated ramparts, corner bastions at the sea edge."""
    ochre = rgb(192, 132, 84)
    dark = rgb(152, 100, 60)
    width = 22
    x0 = x - width // 2
    # ramparts
    c.fill_rect(x0, base - 7, x0 + width, base, ochre)
    for cx in range(x0, x0 + width + 1, 2):
        c.set(cx, base - 8, ochre)
    c.line(x0, base - 7, x0 + width, base - 7, dark)
    # corner bastions — taller square towers
    for tx in (x0, x0 + width - 4):
        c.fill_rect(tx, base - 10, tx + 4, base - 7, ochre)
        c.line(tx, base - 10, tx, base - 7, dark)
        for cx in range(tx, tx + 5, 2):
            c.set(cx, base - 11, ochre)
    # gate
    c.fill_rect(x - 1, base - 4, x + 1, base, rgb(62, 46, 32))
    c.fill_circle(x, base - 4, 1, rgb(62, 46, 32))


def draw_24_setembro(c, x, base):
    """Estádio 24 de Setembro: Bissau's low open national stadium — a
    simple concrete ring, warm yellow seats, tiny covered grandstand."""
    concrete = rgb(204, 196, 178)
    dark = rgb(150, 142, 126)
    width = 24
    x0 = x - width // 2
    c.fill_rect(x0 + 2, base - 4, x0 + width - 2, base, concrete)
    c.line(x0 + 3, base - 2, x0 + width - 3, base - 2, rgb(198, 158, 48))
    c.line(x0 + 4, base - 3, x0 + width - 4, base - 3, rgb(176, 56, 44))
    c.fill_rect(x - 4, base - 7, x + 4, base - 6, rgb(226, 220, 202))
    c.line(x - 4, base - 7, x + 4, base - 7, dark)
    # squat scoreboard mast at one end
    c.line(x0 + width + 1, base, x0 + width + 1, base - 8, dark)
    c.fill_rect(x0 + width - 1, base - 9, x0 + width + 3, base - 7, rgb(66, 72, 78))


def draw_herois_independencia(c, x, base):
    """Monumento dos Heróis da Independência: the white vertical monument —
    soaring concrete flame-form rising from a stepped base."""
    white = rgb(236, 234, 228)
    dark = rgb(190, 188, 182)
    # stepped base
    c.fill_rect(x - 5, base - 1, x + 5, base, white)
    c.fill_rect(x - 3, base - 3, x + 3, base - 1, white)
    c.line(x - 5, base - 1, x + 5, base - 1, dark)
    # soaring flame-form — curved tapering blade
    c.fill_poly([(x - 2, base - 3), (x - 1, base - 14), (x, base - 18), (x + 2, base - 3)], white)
    c.line(x - 2, base - 3, x - 1, base - 14, dark)
    # small star at the peak
    c.set(x, base - 19, GOLD)


LANDMARKS = [
    ("bissau-cathedral", draw_bissau_cathedral, 20),
    ("bissau-central-mosque", draw_bissau_central_mosque, 56),
    ("fortaleza-d-amura", draw_fortaleza_amura, 94),
    ("estadio-24-de-setembro", draw_24_setembro, 130),
    ("monumento-dos-herois-da-independencia", draw_herois_independencia, 162),
]
