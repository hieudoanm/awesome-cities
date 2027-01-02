"""Bespoke landmark portraits for Yamoussoukro — one file per city so
parallel authoring never contends over the monolith.
"""

from generate.landmark_kit import GOLD, INK, paint_dome, rgb


CITY_ID = "yamoussoukro"


def draw_lady_of_peace(c, x, base):
    """Basilica of Our Lady of Peace: the world's largest church — the
    colossal white dome on its drum ringed by the colonnaded plaza,
    St Peter's reborn in ivory coast marble."""
    white = rgb(240, 238, 234)
    dark = rgb(194, 192, 188)
    terra = rgb(206, 172, 128)
    # the colonnaded plaza sweep — curved arms reaching out
    c.fill_rect(x - 14, base - 3, x - 7, base, white)
    c.fill_rect(x + 7, base - 3, x + 14, base, white)
    for cx in range(x - 13, x - 7, 2):
        c.line(cx, base - 3, cx, base, dark)
    for cx in range(x + 8, x + 14, 2):
        c.line(cx, base - 3, cx, base, dark)
    # the basilica body — long nave
    c.fill_rect(x - 6, base - 8, x + 6, base, white)
    for ax in range(x - 5, x + 6, 2):
        c.fill_rect(ax, base - 4, ax, base - 1, rgb(80, 70, 58))
    # the drum — tall ringed cylinder
    c.fill_rect(x - 4, base - 12, x + 4, base - 8, terra)
    for dx in range(x - 3, x + 4, 2):
        c.line(dx, base - 12, dx, base - 8, dark)
    # the colossal dome — dominates everything
    c.fill_ellipse(x, base - 12, 5, 4, white)
    c.line(x - 3, base - 15, x + 3, base - 15, dark)
    # lantern + cross
    c.fill_rect(x - 1, base - 18, x + 1, base - 16, white)
    c.line(x, base - 18, x, base - 20, GOLD)


def draw_presidential_palace(c, x, base):
    """Yamoussoukro Presidential Palace: the modern white villa-complex —
    horizontal layers, deep cantilevered roof planes."""
    white = rgb(236, 234, 228)
    dark = rgb(190, 188, 182)
    width = 22
    x0 = x - width // 2
    # horizontal layered massing
    c.fill_rect(x0, base - 5, x0 + width, base, white)
    c.fill_rect(x0 + 2, base - 8, x0 + width - 3, base - 5, white)
    # deep cantilevered roof planes
    c.fill_rect(x0 - 2, base - 6, x0 + width + 2, base - 5, white)
    c.fill_rect(x0, base - 9, x0 + width - 1, base - 8, white)
    c.line(x0 - 2, base - 6, x0 + width + 2, base - 6, dark)
    c.line(x0, base - 9, x0 + width - 1, base - 9, dark)
    # glazing strips
    c.fill_rect(x0 + 3, base - 4, x0 + width - 4, base - 3, rgb(110, 146, 170))


def draw_civ_museum(c, x, base):
    """Museum of Civilisations of Côte d'Ivoire: the modernist pavilion —
    white sculptural shell, angled supports."""
    white = rgb(234, 232, 226)
    dark = rgb(188, 186, 180)
    width = 18
    x0 = x - width // 2
    # angled support legs — the sculptural lift
    c.line(x0 + 2, base, x0 + 4, base - 4, white)
    c.line(x0 + width - 2, base, x0 + width - 4, base - 4, white)
    c.line(x, base, x, base - 4, white)
    # the floating shell — curved exhibition body
    c.fill_ellipse(x, base - 6, width // 2, 3, white)
    c.fill_rect(x0, base - 7, x0 + width, base - 4, white)
    # glazing band beneath the shell
    c.line(x0 + 2, base - 4, x0 + width - 2, base - 4, rgb(110, 146, 170))
    c.line(x0, base - 7, x0 + width, base - 7, dark)


def draw_yamoussoukro_stadium(c, x, base):
    """Stade de Yamoussoukro: the modern Ivorian bowl — continuous white roof and orange seat band"""
    concrete = rgb(200, 196, 184)
    seat = rgb(208, 104, 42)
    shell = rgb(236, 234, 226)
    accent = rgb(224, 118, 44)
    dark = rgb(118, 122, 126)
    width = 29
    x0 = x - width // 2
    # stepped concrete bowl and colored seat tiers
    c.fill_rect(x0 + 1, base - 5, x0 + width - 1, base, concrete)
    c.fill_rect(x0 + 3, base - 7, x0 + width - 3, base - 5, seat)
    c.line(x0 + 2, base - 2, x0 + width - 2, base - 2, dark)
    c.line(x0 + 4, base - 4, x0 + width - 4, base - 4, dark)
    # continuous floating roof ring
    c.fill_ellipse(x, base - 8, width // 2 - 1, 2, shell)
    c.line(x0 + 2, base - 8, x0 + width - 2, base - 8, dark)
    # identity stripe in the stadium livery
    c.line(x0 + 2, base - 6, x0 + width - 2, base - 6, accent)


def draw_grand_mosque_yamoussoukro(c, x, base):
    """Grand Mosque of Yamoussoukro: the white mosque — central dome,
    twin minarets, wide arcaded prayer hall."""
    white = rgb(240, 238, 232)
    dark = rgb(194, 192, 186)
    c.fill_rect(x - 8, base - 5, x + 8, base, white)
    for ax in range(x - 6, x + 7, 3):
        c.fill_rect(ax, base - 3, ax + 1, base, rgb(84, 72, 58))
    paint_dome(c, x, base - 5, 3, white, dark)
    c.line(x, base - 8, x, base - 10, GOLD)
    for tx in (x - 10, x + 9):
        c.fill_rect(tx, base - 13, tx + 1, base, white)
        c.fill_rect(tx - 1, base - 9, tx + 2, base - 8, dark)
        c.fill_poly([(tx - 1, base - 13), (tx, base - 16), (tx + 2, base - 13)], rgb(100, 104, 112))
        c.line(tx, base - 16, tx, base - 18, GOLD)


LANDMARKS = [
    ("basilica-of-our-lady-of-peace", draw_lady_of_peace, 20),
    ("yamoussoukro-presidential-palace", draw_presidential_palace, 56),
    ("museum-of-civilisations-of-cote-divoire", draw_civ_museum, 94),
    ("stade-de-yamoussoukro", draw_yamoussoukro_stadium, 130),
    ("grand-mosque-yamoussoukro", draw_grand_mosque_yamoussoukro, 162),
]
