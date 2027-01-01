"""Bespoke landmark portraits for Lusaka — one file per city so parallel
authoring never contends over the monolith.
"""

from generate.landmark_kit import GOLD, INK, rgb


CITY_ID = "lusaka"


def draw_freedom_statue(c, x, base):
    """Freedom Statue, Lusaka: zambia's independence icon — the bronze
    man breaking his chains, arms raised, on the stone pedestal."""
    bronze = rgb(110, 96, 64)
    stone = rgb(206, 198, 180)
    dark = rgb(164, 156, 140)
    # tall pedestal
    c.fill_rect(x - 2, base - 7, x + 2, base, stone)
    c.line(x - 2, base - 7, x - 2, base, dark)
    c.line(x + 2, base - 7, x + 2, base, dark)
    c.fill_rect(x - 3, base - 3, x + 3, base - 2, dark)
    c.fill_rect(x - 2, base - 8, x + 2, base - 7, stone)
    # the figure — body with arms raised breaking chains
    c.fill_rect(x - 1, base - 12, x + 1, base - 8, bronze)
    c.set(x, base - 13, bronze)
    # raised arms — diagonal up and out
    c.line(x - 1, base - 11, x - 3, base - 14, bronze)
    c.line(x + 1, base - 11, x + 3, base - 14, bronze)
    # the broken chain links dangling
    c.set(x - 3, base - 13, bronze)
    c.set(x + 3, base - 13, bronze)


def draw_holy_cross_lusaka(c, x, base):
    """Cathedral of the Holy Cross, Lusaka: the modern angular cathedral —
    dramatic folded-concrete silhouette, tall spire fin."""
    concrete = rgb(216, 210, 200)
    dark = rgb(172, 166, 156)
    # folded angular nave — the zigzag modernist profile
    c.fill_poly([(x - 8, base), (x - 7, base - 7), (x - 4, base - 10), (x - 2, base - 8), (x + 1, base - 11), (x + 4, base - 8), (x + 7, base - 10), (x + 8, base), ], concrete)
    c.fill_rect(x - 8, base - 3, x + 8, base, concrete)
    # tall spire fin at the front
    c.fill_poly([(x + 8, base), (x + 9, base - 16), (x + 10, base)], concrete)
    c.line(x + 9, base - 16, x + 9, base - 18, GOLD)


def draw_zambia_museum(c, x, base):
    """National Museum, Lusaka: the modernist museum — long horizontal
    gallery slab, mosaic mural band, deep entry."""
    cream = rgb(228, 222, 208)
    dark = rgb(182, 176, 162)
    mosaic = rgb(150, 120, 90)
    width = 20
    x0 = x - width // 2
    c.fill_rect(x0, base - 7, x0 + width, base, cream)
    # mosaic mural band — the famous facade art
    for mx in range(x0 + 1, x0 + width - 1, 2):
        if (mx - x0) % 4 < 2:
            c.fill_rect(mx, base - 6, mx, base - 4, mosaic)
    c.fill_rect(x - 1, base - 3, x + 1, base, INK)
    c.fill_rect(x0 - 1, base - 8, x0 + width + 1, base - 7, cream)
    c.line(x0 - 1, base - 8, x0 + width + 1, base - 8, dark)


def draw_heroes_stadium(c, x, base):
    """National Heroes Stadium, Lusaka: the memorial bowl — continuous
    ring, sweeping white cantilevered roof."""
    white = rgb(228, 230, 232)
    dark = rgb(182, 186, 192)
    width = 28
    x0 = x - width // 2
    c.fill_rect(x0 + 2, base - 5, x0 + width - 2, base, rgb(96, 102, 112))
    c.fill_rect(x0 + 3, base - 4, x0 + width - 3, base, white)
    c.line(x0 + 3, base - 2, x0 + width - 3, base - 2, dark)
    c.fill_ellipse(x, base - 8, width // 2 - 1, 2, white)
    c.line(x0 + 2, base - 8, x0 + width - 2, base - 8, dark)


def draw_nkwazi_house(c, x, base):
    """Nkwazi House Tower: the government office tower — concrete slab,
    grid windows, small crown fin."""
    concrete = rgb(206, 202, 196)
    dark = rgb(162, 158, 152)
    glass = rgb(110, 146, 170)
    # grid-window slab
    c.fill_rect(x - 4, base - 16, x + 4, base, concrete)
    c.line(x - 4, base - 16, x - 4, base, dark)
    c.line(x + 4, base - 16, x + 4, base, dark)
    for wy in range(base - 2, base - 15, -3):
        for wx in range(x - 3, x + 4, 2):
            c.fill_rect(wx, wy, wx, wy - 1, glass)
    # crown fin
    c.fill_rect(x - 1, base - 18, x + 1, base - 16, concrete)
    c.line(x - 1, base - 18, x + 1, base - 18, dark)


LANDMARKS = [
    ("freedom-statue-lusaka", draw_freedom_statue, 20),
    ("cathedral-of-the-holy-cross-lusaka", draw_holy_cross_lusaka, 56),
    ("national-museum-lusaka", draw_zambia_museum, 94),
    ("national-heroes-stadium", draw_heroes_stadium, 130),
    ("nkwazi-house-tower", draw_nkwazi_house, 162),
]
