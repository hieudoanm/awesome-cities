"""Bespoke landmark portraits for Tabriz — one file per city so parallel
authoring never contends over the monolith.
"""

from generate.landmark_kit import GOLD, INK, rgb


CITY_ID = "tabriz"


def draw_blue_mosque_tabriz(c, x, base):
    """Blue Mosque of Tabriz — the turquoise of islam: the shattered-
    and-restored tile masterpiece, its deep blue pishtaq portal once
    sheathed in the finest mosaic faience of the timurid world."""
    blue = rgb(64, 118, 168)
    dark_blue = rgb(46, 90, 132)
    sand = rgb(226, 208, 172)
    dark = rgb(180, 164, 132)
    width = 14
    x0 = x - width // 2
    c.fill_rect(x0, base - 5, x0 + width, base, sand)
    c.line(x0, base - 5, x0 + width, base - 5, dark)
    # the great blue pishtaq — towering tiled portal
    c.fill_rect(x - 2, base - 10, x + 2, base, blue)
    c.fill_rect(x - 1, base - 5, x + 1, base, INK)
    # mosaic banding — the faience courses
    c.line(x - 2, base - 7, x + 2, base - 7, dark_blue)
    c.line(x - 2, base - 9, x + 2, base - 9, rgb(130, 180, 210))
    # surviving dome behind — smaller blue cap
    c.fill_rect(x - 4, base - 7, x - 3, base - 5, sand)
    c.fill_ellipse(x - 3, base - 7, 2, 2, blue)
    c.line(x - 3, base - 9, x - 3, base - 11, GOLD)


def draw_arg_of_tabriz(c, x, base):
    """Arg of Tabriz — the Ali Shah citadel: the colossal brick ruin,
    a single towering wall-mass of the 14th-century fortress-mosque,
    its great arch scar — the biggest brick relic of the ilkhanids."""
    brick = rgb(186, 122, 76)
    dark = rgb(148, 92, 54)
    width = 12
    x0 = x - width // 2
    # the colossal wall mass — sheer towering slab
    c.fill_rect(x0, base - 13, x0 + width, base, brick)
    c.line(x0, base - 13, x0, base, dark)
    c.line(x0 + width, base - 13, x0 + width, base, dark)
    # the great arch scar — the broken iwan void
    c.fill_rect(x - 1, base - 7, x + 2, base, INK)
    c.set(x - 1, base - 8, INK)
    c.set(x + 2, base - 8, INK)
    c.set(x, base - 9, INK)
    c.set(x + 1, base - 9, INK)
    # broken crest — ruined top edge
    c.set(x0 + 1, base - 14, brick)
    c.set(x0 + 3, base - 14, brick)
    c.set(x0 + 8, base - 14, brick)
    c.set(x0 + 10, base - 14, brick)
    # brick coursing
    c.line(x0, base - 4, x0 + width, base - 4, dark)
    c.line(x0, base - 11, x0 + width, base - 11, dark)


def draw_bazaar_gate(c, x, base):
    """Tabriz Grand Bazaar Gate: the portal of the world's largest
    covered bazaar — arched brick gateway into the vaulted timcheh
    lanes of the silk road's greatest market."""
    brick = rgb(194, 130, 82)
    dark = rgb(156, 98, 58)
    width = 12
    x0 = x - width // 2
    # the vaulted bazaar mass
    c.fill_rect(x0 - 2, base - 5, x0 + width + 2, base, brick)
    c.line(x0 - 2, base - 5, x0 + width + 2, base - 5, dark)
    # vault rib hints
    for rx in range(x0, x0 + width, 4):
        c.fill_ellipse(rx, base - 5, 1, 1, dark)
    # the tall gatehouse portal
    c.fill_rect(x - 2, base - 9, x + 2, base, brick)
    c.line(x - 2, base - 9, x + 2, base - 9, dark)
    # tile band above the arch
    c.line(x - 2, base - 7, x + 2, base - 7, rgb(84, 140, 160))
    # the great arch void
    c.fill_rect(x - 1, base - 5, x + 1, base, INK)
    c.set(x - 1, base - 6, INK)
    c.set(x + 1, base - 6, INK)


def draw_municipality_palace(c, x, base):
    """Tabriz Municipality Palace: the qajar-era city hall — the white
    colonnaded edifice with its central clock pediment, eagle-crowned,
    german-designed municipal pride."""
    white = rgb(240, 238, 232)
    dark = rgb(194, 192, 186)
    width = 16
    x0 = x - width // 2
    c.fill_rect(x0, base - 6, x0 + width, base, white)
    c.line(x0, base - 6, x0 + width, base - 6, dark)
    # colonnade
    for px in range(x0 + 1, x0 + width, 3):
        c.line(px, base - 4, px, base, dark)
    # central pediment with clock
    c.fill_poly([(x - 2, base - 6), (x, base - 9), (x + 2, base - 6)], white)
    c.line(x - 2, base - 6, x, base - 9, dark)
    c.line(x, base - 9, x + 2, base - 6, dark)
    c.fill_circle(x, base - 7, 1, INK)
    c.set(x, base - 7, white)
    # corner quoins hint
    c.line(x0, base - 6, x0, base, dark)
    c.line(x0 + width, base - 6, x0 + width, base, dark)


def draw_tabriz_stadium(c, x, base):
    """Yadegar-e Emam Stadium: the vast Tractor bowl — warm ochre cladding under a deep cantilevered grandstand roof"""
    concrete = rgb(198, 178, 142)
    seat = rgb(164, 72, 48)
    shell = rgb(226, 218, 204)
    accent = rgb(210, 130, 42)
    dark = rgb(118, 122, 126)
    width = 30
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


LANDMARKS = [
    ("blue-mosque-tabriz", draw_blue_mosque_tabriz, 20),
    ("arg-of-tabriz", draw_arg_of_tabriz, 56),
    ("tabriz-grand-bazaar-gate", draw_bazaar_gate, 94),
    ("tabriz-municipality-palace", draw_municipality_palace, 130),
    ("tabriz-stadium", draw_tabriz_stadium, 162),
]
