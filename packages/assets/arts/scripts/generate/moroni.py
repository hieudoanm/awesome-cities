"""Bespoke landmark portraits for Moroni — one file per city so parallel
authoring never contends over the monolith.
"""

from generate.landmark_kit import GOLD, INK, paint_dome, rgb


CITY_ID = "moroni"


def draw_grande_mosquee(c, x, base):
    """Grande Mosquee du Vendredi, Moroni: the friday mosque — white
    swahili-coast prayer hall, square minaret, green accents."""
    white = rgb(240, 238, 232)
    dark = rgb(194, 192, 186)
    green = rgb(74, 130, 86)
    c.fill_rect(x - 8, base - 6, x + 6, base, white)
    c.line(x - 8, base - 6, x + 6, base - 6, dark)
    # crenellated parapet — swahili coast detail
    for cx in range(x - 8, x + 7, 2):
        c.set(cx, base - 7, white)
    paint_dome(c, x - 1, base - 6, 3, green)
    for wx in range(x - 6, x + 5, 3):
        c.fill_rect(wx, base - 4, wx, base - 2, INK)
    # square swahili minaret
    tx = x + 9
    c.fill_rect(tx - 1, base - 12, tx + 1, base, white)
    c.line(tx - 1, base - 12, tx - 1, base, dark)
    c.fill_rect(tx - 2, base - 13, tx + 2, base - 12, white)
    c.fill_poly([(tx - 2, base - 13), (tx, base - 16), (tx + 2, base - 13)], green)


def draw_moroni_cathedral(c, x, base):
    """Moroni Cathedral: the small catholic cathedral — white gabled
    nave, small bell tower."""
    white = rgb(238, 236, 230)
    dark = rgb(192, 190, 184)
    slate = rgb(98, 102, 110)
    c.fill_rect(x - 7, base - 7, x + 5, base, white)
    c.fill_poly([(x - 7, base - 7), (x - 1, base - 11), (x + 5, base - 7)], slate)
    for wx in range(x - 5, x + 4, 3):
        c.line(wx, base - 2, wx, base - 5, INK)
    tx = x + 8
    c.fill_rect(tx - 1, base - 11, tx + 1, base, white)
    c.fill_rect(tx - 1, base - 9, tx + 1, base - 7, INK)
    c.fill_poly([(tx - 2, base - 11), (tx, base - 14), (tx + 2, base - 11)], slate)
    c.line(tx, base - 14, tx, base - 16, GOLD)


def draw_moroni_lighthouse(c, x, base):
    """Moroni Lighthouse: the harbor light — tapering white tower on the
    volcanic shore, lantern room."""
    white = rgb(238, 238, 234)
    dark = rgb(192, 192, 188)
    water = rgb(96, 132, 164)
    basalt = rgb(96, 92, 88)
    c.fill_rect(x - 7, base - 1, x + 7, base, water)
    c.fill_rect(x - 5, base - 2, x - 1, base - 1, basalt)
    c.fill_poly([(x - 2, base), (x - 1, base - 11), (x + 1, base - 11), (x + 2, base)], white)
    c.line(x - 2, base, x - 1, base - 11, dark)
    c.line(x + 2, base, x + 1, base - 11, dark)
    c.fill_rect(x - 2, base - 12, x + 2, base - 11, dark)
    c.fill_rect(x - 1, base - 14, x + 1, base - 12, rgb(190, 76, 56))
    c.fill_poly([(x - 1, base - 14), (x, base - 16), (x + 1, base - 14)], rgb(88, 92, 100))


def draw_stade_moroni(c, x, base):
    """Stade de Moroni: a small island ground at the foot of green volcanic
    slopes — low white ring, one simple roof."""
    concrete = rgb(212, 208, 196)
    dark = rgb(154, 150, 140)
    width = 22
    x0 = x - width // 2
    # green volcanic shoulder rising behind the little ground
    c.fill_poly([(x0 - 2, base - 4), (x - 2, base - 12), (x0 + width + 3, base - 4)], rgb(64, 128, 76))
    c.fill_rect(x0 + 2, base - 4, x0 + width - 2, base, concrete)
    c.line(x0 + 2, base - 2, x0 + width - 2, base - 2, dark)
    c.fill_rect(x0 + 4, base - 3, x0 + width - 4, base - 2, rgb(54, 122, 70))
    c.fill_rect(x - 4, base - 7, x + 4, base - 6, rgb(232, 228, 216))
    c.line(x - 4, base - 7, x + 4, base - 7, dark)


def draw_ancienne_mosquee(c, x, base):
    """Ancienne Mosquee de Vendredi: the old friday mosque — centuries-old
    coral-lime mass, arched colonnade, medina landmark."""
    coral = rgb(224, 210, 188)
    dark = rgb(180, 166, 146)
    c.fill_rect(x - 8, base - 6, x + 8, base, coral)
    c.line(x - 8, base - 6, x + 8, base - 6, dark)
    # arched colonnade — the old prayer hall's rhythm
    for ax in range(x - 6, x + 7, 4):
        c.fill_rect(ax, base - 4, ax + 1, base, INK)
        c.set(ax, base - 5, INK)
        c.set(ax + 1, base - 5, INK)
    # small domelets along the roofline
    for dx in range(x - 6, x + 7, 4):
        c.fill_ellipse(dx, base - 6, 1, 1, coral)


LANDMARKS = [
    ("grande-mosquee-du-vendredi", draw_grande_mosquee, 20),
    ("moroni-cathedral", draw_moroni_cathedral, 56),
    ("moroni-lighthouse", draw_moroni_lighthouse, 94),
    ("stade-de-moroni", draw_stade_moroni, 130),
    ("ancienne-mosquee-monument", draw_ancienne_mosquee, 162),
]
