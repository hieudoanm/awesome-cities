"""Bespoke landmark portraits for Brazzaville — one file per city so
parallel authoring never contends over the monolith.
"""

from generate.landmark_kit import GOLD, INK, rgb


CITY_ID = "brazzaville"


def draw_sainte_anne(c, x, base):
    """Basilique Sainte-Anne du Congo: the modernist masterpiece — the
    great green-tiled saddle roof sweeping up in a curve, brick piers."""
    brick = rgb(168, 100, 66)
    dark = rgb(132, 76, 52)
    green = rgb(74, 128, 92)
    # the great saddle roof — the hyperbolic sweep, green tiled
    c.fill_poly([(x - 9, base), (x - 8, base - 6), (x - 5, base - 10), (x, base - 12), (x + 5, base - 10), (x + 8, base - 6), (x + 9, base), (x + 6, base), (x + 4, base - 7), (x, base - 9), (x - 4, base - 7), (x - 6, base)], green)
    c.line(x - 8, base - 6, x - 5, base - 10, dark)
    c.line(x + 5, base - 10, x + 8, base - 6, dark)
    # brick piers at the ends
    c.fill_rect(x - 9, base - 5, x - 7, base, brick)
    c.fill_rect(x + 7, base - 5, x + 9, base, brick)
    # entrance
    c.fill_rect(x - 1, base - 3, x + 1, base, INK)


def draw_nabemba(c, x, base):
    """Nabemba Tower — the Elf Tower: the cylindrical concrete tower,
    tallest in the congo — the drum-stack silhouette."""
    concrete = rgb(214, 212, 208)
    dark = rgb(170, 168, 164)
    glass = rgb(110, 146, 170)
    # cylindrical shaft — rounded top profile
    c.fill_rect(x - 3, base - 20, x + 3, base, concrete)
    c.fill_ellipse(x, base - 20, 3, 1, concrete)
    c.line(x - 3, base - 20, x - 3, base, dark)
    c.line(x + 3, base - 20, x + 3, base, dark)
    # window bands ringing the drum
    for wy in range(base - 2, base - 19, -3):
        c.line(x - 3, wy, x + 3, wy, glass)
    # small crown mast
    c.line(x, base - 21, x, base - 24, dark)


def draw_brazza_memorial(c, x, base):
    """Pierre Savorgnan de Brazza Memorial: the white marble modern
    memorial — angular folded planes, glass drum, the founder's tomb."""
    marble = rgb(236, 236, 232)
    dark = rgb(190, 190, 186)
    glass = rgb(110, 146, 170)
    # angular folded planes — the sweeping modernist wings
    c.fill_poly([(x - 8, base), (x - 7, base - 7), (x - 3, base - 10), (x - 1, base - 6), (x - 1, base)], marble)
    c.fill_poly([(x + 1, base), (x + 1, base - 6), (x + 3, base - 10), (x + 7, base - 7), (x + 8, base)], marble)
    c.line(x - 7, base - 7, x - 3, base - 10, dark)
    c.line(x + 3, base - 10, x + 7, base - 7, dark)
    # central glass drum — the tomb chamber
    c.fill_rect(x - 1, base - 4, x + 1, base, glass)
    c.fill_ellipse(x, base - 4, 2, 1, glass)


def draw_eboue_stadium(c, x, base):
    """Felix Eboue Stadium: the national bowl — continuous ring,
    simple cantilevered main-stand roof."""
    concrete = rgb(198, 196, 190)
    dark = rgb(158, 156, 150)
    width = 24
    x0 = x - width // 2
    c.fill_rect(x0 + 2, base - 5, x0 + width - 2, base, concrete)
    c.fill_rect(x0 + 4, base - 7, x0 + width - 4, base - 5, rgb(94, 100, 110))
    c.line(x0 + 2, base - 2, x0 + width - 2, base - 2, dark)
    c.fill_rect(x - 6, base - 9, x + 6, base - 8, concrete)
    c.line(x - 6, base - 9, x + 6, base - 9, dark)


def draw_corniche_bridge(c, x, base):
    """Corniche Bridge, Brazzaville: the congo river crossing — concrete
    beam deck on twin piers, low pylons."""
    concrete = rgb(206, 204, 198)
    dark = rgb(162, 160, 154)
    water = rgb(96, 132, 164)
    width = 26
    x0 = x - width // 2
    c.fill_rect(x0, base - 1, x0 + width, base, water)
    # deck
    c.fill_rect(x0, base - 5, x0 + width, base - 3, concrete)
    c.line(x0, base - 5, x0 + width, base - 5, dark)
    # twin piers
    for px in (x - 7, x + 6):
        c.fill_rect(px, base - 3, px + 2, base - 1, concrete)
    # low pylons + stays
    c.fill_rect(x - 1, base - 10, x + 1, base - 5, concrete)
    c.line(x - 1, base - 9, x - 9, base - 5, dark)
    c.line(x + 1, base - 9, x + 9, base - 5, dark)


LANDMARKS = [
    ("basilique-sainte-anne-brazzaville", draw_sainte_anne, 20),
    ("nabemba-tower", draw_nabemba, 56),
    ("pierre-savorgnan-de-brazza-memorial", draw_brazza_memorial, 94),
    ("felix-eboue-stadium", draw_eboue_stadium, 130),
    ("corniche-bridge", draw_corniche_bridge, 162),
]
