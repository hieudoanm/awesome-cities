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
    """Mogadishu Lighthouse: the italian-era harbor light — tapering
    white shaft, gallery, lantern, indian ocean base."""
    white = rgb(238, 238, 234)
    dark = rgb(192, 192, 188)
    water = rgb(96, 132, 164)
    c.fill_rect(x - 7, base - 1, x + 7, base, water)
    c.fill_poly([(x - 2, base), (x - 1, base - 12), (x + 1, base - 12), (x + 2, base)], white)
    c.line(x - 2, base, x - 1, base - 12, dark)
    c.line(x + 2, base, x + 1, base - 12, dark)
    c.fill_rect(x - 2, base - 13, x + 2, base - 12, dark)
    c.fill_rect(x - 1, base - 15, x + 1, base - 13, rgb(190, 76, 56))
    c.fill_poly([(x - 1, base - 15), (x, base - 17), (x + 1, base - 15)], rgb(88, 92, 100))


def draw_mogadishu_stadium(c, x, base):
    """Mogadishu Stadium: the historic bowl — continuous ring, simple
    cantilevered main-stand roof."""
    concrete = rgb(198, 196, 190)
    dark = rgb(158, 156, 150)
    width = 24
    x0 = x - width // 2
    c.fill_rect(x0 + 2, base - 5, x0 + width - 2, base, concrete)
    c.fill_rect(x0 + 4, base - 7, x0 + width - 4, base - 5, rgb(94, 100, 110))
    c.line(x0 + 2, base - 2, x0 + width - 2, base - 2, dark)
    c.fill_rect(x - 6, base - 9, x + 6, base - 8, concrete)
    c.line(x - 6, base - 9, x + 6, base - 9, dark)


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
