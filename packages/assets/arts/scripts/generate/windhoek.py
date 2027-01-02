"""Bespoke landmark portraits for Windhoek — one file per city so
parallel authoring never contends over the monolith.
"""

from generate.landmark_kit import GOLD, INK, rgb


CITY_ID = "windhoek"


def draw_christ_church(c, x, base):
    """Christ Church, Windhoek: the german lutheran landmark — sandstone
    romanesque mass, the soaring spire, windhoek's icon."""
    sandstone = rgb(212, 188, 152)
    dark = rgb(170, 148, 116)
    slate = rgb(96, 100, 108)
    # nave mass
    c.fill_rect(x - 7, base - 7, x + 4, base, sandstone)
    c.fill_poly([(x - 7, base - 7), (x - 1, base - 11), (x + 4, base - 7)], slate)
    for wx in range(x - 5, x + 3, 3):
        c.line(wx, base - 2, wx, base - 5, INK)
    # the soaring spire — the romanesque tower
    tx = x + 8
    c.fill_rect(tx - 2, base - 13, tx + 2, base, sandstone)
    c.line(tx - 2, base - 13, tx - 2, base, dark)
    c.line(tx + 2, base - 13, tx + 2, base, dark)
    c.fill_rect(tx - 1, base - 10, tx + 1, base - 7, INK)
    # the tall pointed cap
    c.fill_poly([(tx - 3, base - 13), (tx, base - 20), (tx + 3, base - 13)], slate)
    c.line(tx - 3, base - 13, tx, base - 20, dark)
    c.line(tx, base - 20, tx, base - 22, GOLD)


def draw_tintenpalast(c, x, base):
    """Tintenpalast — the 'ink palace': the german colonial
    administrative seat — long sandstone mass, veranda balconies,
    now namibia's parliament."""
    sandstone = rgb(214, 194, 162)
    dark = rgb(172, 154, 124)
    iron = rgb(150, 128, 100)
    width = 22
    x0 = x - width // 2
    c.fill_rect(x0, base - 8, x0 + width, base, sandstone)
    c.line(x0, base - 8, x0 + width, base - 8, dark)
    # veranda balconies — the two-storey colonial galleries
    for px in range(x0 + 1, x0 + width, 2):
        c.line(px, base - 4, px, base, dark)
    c.fill_rect(x0 - 1, base - 5, x0 + width + 1, base - 4, iron)
    for px in range(x0 + 1, x0 + width, 2):
        c.line(px, base - 7, px, base - 5, dark)
    # central gable
    c.fill_rect(x - 2, base - 9, x + 2, base - 8, sandstone)
    c.fill_poly([(x - 2, base - 9), (x, base - 11), (x + 2, base - 9)], sandstone)


def draw_alte_feste(c, x, base):
    """Alte Feste: the old fortress — the german schutztruppe fort —
    white-walled mass, corner tower, the oldest building in windhoek."""
    white = rgb(238, 234, 224)
    dark = rgb(192, 188, 178)
    # white-walled fort mass
    c.fill_rect(x - 9, base - 5, x + 9, base, white)
    c.line(x - 9, base - 5, x + 9, base - 5, dark)
    # crenellated parapet
    for cx in range(x - 8, x + 9, 2):
        c.set(cx, base - 6, white)
    # corner tower — the fort's lookout
    tx = x + 7
    c.fill_rect(tx - 1, base - 9, tx + 1, base, white)
    c.line(tx - 1, base - 9, tx - 1, base, dark)
    c.fill_rect(tx - 2, base - 10, tx + 2, base - 9, white)
    c.fill_poly([(tx - 2, base - 10), (tx, base - 13), (tx + 2, base - 10)], rgb(120, 116, 110))
    # gate
    c.fill_rect(x - 1, base - 2, x + 1, base, INK)


def draw_independence_museum(c, x, base):
    """Independence Memorial Museum, Windhoek: the north-korean-built
    monument-museum — the angular modernist shaft, balcony crown."""
    concrete = rgb(208, 204, 198)
    dark = rgb(164, 160, 154)
    glass = rgb(110, 146, 170)
    # flared angular shaft — the socialist-realist massing
    c.fill_poly([(x - 4, base), (x - 3, base - 6), (x - 2, base - 14), (x + 2, base - 14), (x + 3, base - 6), (x + 4, base)], concrete)
    c.line(x - 4, base, x - 3, base - 6, dark)
    c.line(x + 4, base, x + 3, base - 6, dark)
    # balcony crown — the viewing deck
    c.fill_rect(x - 3, base - 15, x + 3, base - 14, concrete)
    c.fill_rect(x - 2, base - 17, x + 2, base - 15, glass)
    c.line(x - 3, base - 15, x + 3, base - 15, dark)
    # small pyramid cap
    c.fill_poly([(x - 2, base - 17), (x, base - 20), (x + 2, base - 17)], rgb(100, 104, 112))


def draw_independence_stadium_wh(c, x, base):
    """Independence Stadium, Windhoek: the Namibian national bowl — simple open concrete ring with blue seating and four masts"""
    concrete = rgb(194, 190, 182)
    seat = rgb(54, 96, 150)
    shell = rgb(232, 230, 220)
    accent = rgb(44, 108, 168)
    dark = rgb(118, 122, 126)
    width = 25
    x0 = x - width // 2
    # stepped concrete bowl and colored seat tiers
    c.fill_rect(x0 + 1, base - 5, x0 + width - 1, base, concrete)
    c.fill_rect(x0 + 3, base - 7, x0 + width - 3, base - 5, seat)
    c.line(x0 + 2, base - 2, x0 + width - 2, base - 2, dark)
    c.line(x0 + 4, base - 4, x0 + width - 4, base - 4, dark)
    # open bowl with tall corner floodlight pylons
    for fx in (x0 - 1, x0 + width + 1):
        c.line(fx, base, fx, base - 12, dark)
        c.fill_rect(fx - 1, base - 14, fx + 1, base - 12, shell)
        c.line(fx - 1, base - 13, fx + 1, base - 13, accent)
    # identity stripe in the stadium livery
    c.line(x0 + 2, base - 6, x0 + width - 2, base - 6, accent)


LANDMARKS = [
    ("christ-church-windhoek", draw_christ_church, 20),
    ("tintenpalast", draw_tintenpalast, 56),
    ("alte-feste-fort", draw_alte_feste, 94),
    ("independence-memorial-museum", draw_independence_museum, 130),
    ("independence-stadium-windhoek", draw_independence_stadium_wh, 162),
]
