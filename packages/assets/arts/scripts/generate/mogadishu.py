"""Bespoke landmark portraits for Mogadishu — one file per city so
parallel authoring never contends over the monolith.
"""

from generate.landmark_kit import GOLD, INK, paint_dome, rgb


CITY_ID = "mogadishu"


def draw_arbaa_rukun(c, x, base):
    """Arba'a Rukun Mosque — the 'four pillars': the medieval coral-stone
    mosque of 1269 — squat stone mass, four corner pillars, small dome."""
    coral = rgb(222, 208, 186)
    dark = rgb(178, 164, 144)
    # squat coral-stone mass
    c.fill_rect(x - 7, base - 6, x + 7, base, coral)
    c.line(x - 7, base - 6, x + 7, base - 6, dark)
    # the four corner pillars — the mosque's name
    for px in (x - 7, x - 3, x + 3, x + 7):
        c.fill_rect(px - 1, base - 8, px + 1, base, coral)
        c.line(px - 1, base - 8, px - 1, base, dark)
    # small central dome
    paint_dome(c, x, base - 6, 2, coral)
    # arched mihrab front
    c.fill_rect(x - 1, base - 3, x + 1, base, INK)


def draw_mogadishu_cathedral_ruins(c, x, base):
    """Cathedral of Mogadishu — ruins: the destroyed sicilian-gothic
    cathedral — broken walls standing open to the sky, the fractured
    arch, a memory of the old city."""
    stone = rgb(214, 202, 182)
    dark = rgb(168, 156, 138)
    # broken west wall — full height at the center, crumbling to the sides
    c.fill_poly([(x - 8, base), (x - 8, base - 6), (x - 5, base - 8), (x - 4, base), ], stone)
    c.fill_poly([(x - 4, base), (x - 4, base - 9), (x - 2, base - 11), (x + 2, base - 11), (x + 4, base - 9), (x + 4, base)], stone)
    c.fill_poly([(x + 4, base), (x + 5, base - 7), (x + 8, base - 5), (x + 8, base)], stone)
    # the fractured gothic arch — the surviving rose window scar
    c.fill_poly([(x - 2, base - 11), (x, base - 14), (x + 2, base - 11)], stone)
    c.line(x - 2, base - 11, x, base - 14, dark)
    # jagged broken edges
    c.set(x - 6, base - 8, stone)
    c.set(x + 6, base - 6, stone)
    c.set(x, base - 15, dark)


def draw_mogadishu_lighthouse(c, x, base):
    """Mogadishu Lighthouse: Al-Munaara at the old harbour — the hexagonal
    Italian stone tower left as a hollow, partially collapsed war ruin."""
    stone = rgb(190, 176, 148)
    dark = rgb(126, 112, 92)
    water = rgb(82, 124, 156)
    rust = rgb(128, 82, 56)
    c.fill_rect(x - 8, base - 1, x + 8, base, water)
    c.fill_poly([(x - 3, base - 1), (x - 2, base - 12), (x, base - 14), (x + 2, base - 12), (x + 3, base - 1)], stone)
    c.fill_poly([(x - 1, base - 12), (x + 1, base - 10), (x + 2, base - 13), (x, base - 14)], dark)
    c.fill_rect(x - 1, base - 7, x + 1, base - 5, INK)
    c.set(x, base - 10, INK)
    c.line(x - 2, base - 3, x + 2, base - 3, dark)
    c.line(x + 2, base - 12, x + 4, base - 15, rust)
    c.fill_rect(x - 5, base - 2, x - 3, base - 1, stone)


def draw_mogadishu_stadium(c, x, base):
    """Mogadishu Stadium: Somalia's vast Chinese-built 1977 oval — one huge
    open single tier of scarred concrete around the renewed artificial pitch."""
    concrete = rgb(184, 172, 148)
    dark = rgb(116, 106, 90)
    pale = rgb(210, 202, 182)
    turf = rgb(58, 138, 78)
    c.fill_ellipse(x, base - 4, 15, 6, concrete)
    c.fill_ellipse(x, base - 4, 12, 4, dark)
    c.fill_ellipse(x, base - 4, 9, 3, concrete)
    c.fill_ellipse(x, base - 4, 6, 2, turf)
    for px in range(x - 12, x + 13, 4):
        c.line(px, base - 6, px, base, dark)
    for px in (x - 14, x + 14):
        c.line(px, base, px, base - 11, dark)
        c.fill_rect(px - 1, base - 12, px + 1, base - 11, pale)
    c.line(x - 10, base - 6, x + 10, base - 6, pale)


def draw_union_mosque(c, x, base):
    """Union Mosque — Masjidka Isbahaysiga: the great saudi-built mosque —
    vast white prayer hall, huge central dome, four minarets."""
    white = rgb(240, 238, 232)
    dark = rgb(194, 192, 186)
    gold = rgb(196, 158, 88)
    c.fill_rect(x - 9, base - 6, x + 9, base, white)
    c.line(x - 9, base - 6, x + 9, base - 6, dark)
    paint_dome(c, x, base - 6, 4, gold)
    for wx in range(x - 7, x + 8, 3):
        c.fill_rect(wx, base - 4, wx, base - 2, INK)
    for tx in (x - 11, x - 9, x + 9, x + 10):
        c.fill_rect(tx, base - 13, tx + 1, base, white)
        c.fill_rect(tx - 1, base - 10, tx + 2, base - 9, dark)
        c.fill_poly([(tx - 1, base - 13), (tx, base - 16), (tx + 2, base - 13)], gold)


LANDMARKS = [
    ("arba-a-rukun-mosque", draw_arbaa_rukun, 20),
    ("cathedral-of-mogadishu-ruins", draw_mogadishu_cathedral_ruins, 56),
    ("mogadishu-lighthouse", draw_mogadishu_lighthouse, 94),
    ("mogadishu-stadium", draw_mogadishu_stadium, 130),
    ("union-mosque-mogadishu", draw_union_mosque, 162),
]
