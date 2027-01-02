"""Bespoke landmark portraits for Kuwait City — one file per city so
parallel authoring never contends over the monolith.
"""

from generate.landmark_kit import GOLD, INK, rgb


CITY_ID = "kuwait-city"


def draw_kuwait_towers(c, x, base):
    """Kuwait Towers: the three sea-side towers — blue-green enameled
    globes on needle shafts: the great sphere atop the tallest, the
    mushroom water spheres — the nation's silhouette."""
    shaft = rgb(236, 234, 228)
    globe = rgb(96, 172, 164)
    dark = rgb(70, 128, 122)
    # the tallest tower — needle + two globes
    tx = x - 4
    c.fill_poly([(tx - 1, base), (tx, base - 17), (tx + 1, base - 17), (tx + 2, base)], shaft)
    c.fill_circle(tx, base - 12, 2, globe)
    c.fill_circle(tx + 1, base - 5, 2, globe)
    c.line(tx, base - 17, tx, base - 20, shaft)
    # the middle tower — mushroom single globe
    tx2 = x + 4
    c.fill_poly([(tx2 - 1, base), (tx2, base - 13), (tx2 + 1, base - 13), (tx2 + 2, base)], shaft)
    c.fill_circle(tx2 + 1, base - 10, 2, globe)
    # the small needle — bare illumination spike
    c.line(x + 9, base, x + 9, base - 9, shaft)
    # globe shading accents
    c.set(tx - 1, base - 12, dark)
    c.set(tx2, base - 10, dark)


def draw_grand_mosque_kuwait(c, x, base):
    """Grand Mosque of Kuwait: the islamic-andalusian masterpiece —
    broad domed mass, the great central dome, single tall square-shaft
    minaret."""
    cream = rgb(238, 230, 210)
    dark = rgb(192, 184, 164)
    lead = rgb(110, 116, 124)
    width = 18
    x0 = x - width // 2
    c.fill_rect(x0, base - 6, x0 + width, base, cream)
    c.line(x0, base - 6, x0 + width, base - 6, dark)
    c.fill_ellipse(x - 4, base - 6, 2, 2, lead)
    c.fill_ellipse(x + 4, base - 6, 2, 2, lead)
    c.fill_rect(x - 2, base - 8, x + 2, base - 6, cream)
    c.fill_ellipse(x, base - 8, 3, 2, lead)
    c.line(x, base - 10, x, base - 12, GOLD)
    for wx in range(x0 + 2, x0 + width - 1, 3):
        c.fill_rect(wx, base - 4, wx, base - 2, INK)
    # single square-shaft minaret — the andalusian form
    tx = x0 + width + 1
    c.fill_rect(tx, base - 13, tx + 2, base, cream)
    c.line(tx, base - 13, tx, base, dark)
    c.fill_rect(tx - 1, base - 10, tx + 3, base - 9, dark)
    c.fill_ellipse(tx + 1, base - 13, 1, 1, lead)


def draw_liberation_tower(c, x, base):
    """Liberation Tower: the telecommunications icon — the tapering
    concrete shaft, the great revolving observation pod, the antenna —
    the second-tallest structure in kuwait."""
    concrete = rgb(214, 210, 202)
    dark = rgb(172, 168, 160)
    red = rgb(196, 70, 58)
    # tapering shaft
    c.fill_poly([(x - 2, base), (x - 1, base - 14), (x + 1, base - 14), (x + 2, base)], concrete)
    c.line(x - 2, base, x - 1, base - 14, dark)
    c.line(x + 2, base, x + 1, base - 14, dark)
    # the revolving observation pod — bulging saucer drum
    c.fill_ellipse(x, base - 15, 3, 2, concrete)
    c.line(x - 3, base - 15, x + 3, base - 15, dark)
    c.line(x - 3, base - 14, x + 3, base - 14, red)
    # antenna mast
    c.line(x, base - 17, x, base - 22, dark)
    c.line(x, base - 20, x, base - 22, red)


def draw_kuwait_museum(c, x, base):
    """Kuwait National Museum: the modernist heritage campus — low
    white masses under thin shell roofs, the great planetarium dome."""
    white = rgb(236, 234, 228)
    dark = rgb(190, 188, 182)
    width = 18
    x0 = x - width // 2
    # low horizontal masses
    c.fill_rect(x0, base - 4, x0 + width - 5, base, white)
    c.line(x0, base - 4, x0 + width - 5, base - 4, dark)
    for wx in range(x0 + 1, x0 + width - 6, 3):
        c.fill_rect(wx, base - 3, wx + 1, base - 1, rgb(100, 128, 148))
    # the planetarium dome — the great hemisphere
    c.fill_rect(x0 + width - 4, base - 5, x0 + width, base, white)
    c.fill_ellipse(x0 + width - 2, base - 5, 3, 2, white)
    c.line(x0 + width - 2, base - 7, x0 + width - 2, base - 8, dark)


def draw_jaber_stadium(c, x, base):
    """Jaber Al-Ahmad International Stadium: the jewel bowl — blue-and-white circular wrapper carrying a continuous floating roof"""
    concrete = rgb(196, 204, 210)
    seat = rgb(44, 96, 156)
    shell = rgb(236, 238, 238)
    accent = rgb(34, 80, 150)
    dark = rgb(118, 122, 126)
    width = 30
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


LANDMARKS = [
    ("kuwait-towers", draw_kuwait_towers, 20),
    ("grand-mosque-of-kuwait", draw_grand_mosque_kuwait, 56),
    ("liberation-tower-kuwait", draw_liberation_tower, 94),
    ("kuwait-national-museum", draw_kuwait_museum, 130),
    ("jaber-al-ahmad-stadium", draw_jaber_stadium, 162),
]
