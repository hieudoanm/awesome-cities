"""Bespoke landmark portraits for Pretoria — one file per city so
parallel authoring never contends over the monolith.
"""

from generate.landmark_kit import GOLD, INK, rgb


CITY_ID = "pretoria"


def draw_union_buildings(c, x, base):
    """Union Buildings: herbert baker's masterpiece — the long sandstone
    terraces sweeping in a shallow arc, twin domed towers framing the
    great colonnade, the seat of south african government."""
    sandstone = rgb(214, 188, 152)
    dark = rgb(172, 148, 116)
    copper = rgb(108, 148, 122)
    width = 26
    x0 = x - width // 2
    # the long arcaded wings
    c.fill_rect(x0, base - 6, x0 + width, base, sandstone)
    for px in range(x0 + 2, x0 + width - 1, 3):
        c.fill_rect(px, base - 3, px, base, dark)
    c.line(x0, base - 6, x0 + width, base - 6, dark)
    # the twin domed towers — the building's signature
    for tx in (x0 + 2, x0 + width - 5):
        c.fill_rect(tx, base - 9, tx + 3, base - 6, sandstone)
        c.line(tx, base - 9, tx, base - 6, dark)
        c.fill_ellipse(tx + 1, base - 9, 2, 2, copper)
        c.line(tx + 1, base - 11, tx + 1, base - 13, GOLD)
    # central colonnade block
    c.fill_rect(x - 3, base - 8, x + 3, base - 6, sandstone)
    c.fill_poly([(x - 3, base - 8), (x, base - 10), (x + 3, base - 8)], sandstone)


def draw_voortrekker(c, x, base):
    """Voortrekker Monument: the granite monolith — the vast square
    mass of rustenburg stone, the arched entrance niche, the dome's
    cenotaph shaft above the heroic frieze."""
    granite = rgb(178, 152, 122)
    dark = rgb(142, 118, 92)
    # the vast cubic mass — monumentality in stone
    c.fill_rect(x - 8, base - 11, x + 8, base, granite)
    c.line(x - 8, base - 11, x + 8, base - 11, dark)
    c.line(x - 8, base - 11, x - 8, base, dark)
    c.line(x + 8, base - 11, x + 8, base, dark)
    # the great arched entrance niche — recessed void
    c.fill_rect(x - 2, base - 8, x + 2, base, INK)
    c.fill_poly([(x - 2, base - 8), (x, base - 10), (x + 2, base - 8)], INK)
    # the shallow stepped cap — the dome's outer form
    c.fill_rect(x - 6, base - 12, x + 6, base - 11, granite)
    c.fill_rect(x - 4, base - 13, x + 4, base - 12, granite)
    c.line(x - 6, base - 12, x + 6, base - 12, dark)
    # flanking niches
    for nx in (x - 6, x + 5):
        c.fill_rect(nx, base - 5, nx + 1, base - 3, dark)


def draw_church_square(c, x, base):
    """Church Square, Pretoria: the historic heart — the oude raadsaal's
    ornate gables and corner tower, kruger's square."""
    cream = rgb(224, 212, 188)
    dark = rgb(180, 168, 144)
    terra = rgb(168, 98, 66)
    width = 16
    x0 = x - width // 2
    # the oude raadsaal — ornate dutch-gabled mass
    c.fill_rect(x0, base - 7, x0 + width, base, cream)
    c.line(x0, base - 7, x0 + width, base - 7, dark)
    for wx in range(x0 + 2, x0 + width - 1, 4):
        c.fill_rect(wx, base - 5, wx + 1, base - 2, rgb(100, 128, 148))
    # dutch gable — curved shoulders
    c.fill_poly([(x - 3, base - 7), (x - 1, base - 9), (x + 1, base - 9), (x + 3, base - 7)], cream)
    c.set(x - 3, base - 8, cream)
    c.set(x + 3, base - 8, cream)
    # corner tower with red cap
    tx = x0 + width - 1
    c.fill_rect(tx, base - 10, tx + 2, base, cream)
    c.fill_poly([(tx - 1, base - 10), (tx + 1, base - 13), (tx + 3, base - 10)], terra)


def draw_loftus(c, x, base):
    """Loftus Versfeld: Pretoria's tight rectangular rugby ground — steep
    blue stands hard against the pitch and a long white grandstand roof."""
    blue = rgb(46, 82, 156)
    dark = rgb(116, 122, 130)
    white = rgb(228, 228, 222)
    width = 27
    x0 = x - width // 2
    # rectangular four-stand enclosure, no athletics bowl
    c.fill_rect(x0 + 2, base - 7, x0 + width - 2, base, blue)
    c.fill_rect(x0 + 5, base - 4, x0 + width - 5, base - 1, rgb(54, 124, 70))
    c.line(x0 + 2, base - 5, x0 + width - 2, base - 5, dark)
    c.line(x0 + 2, base - 2, x0 + width - 2, base - 2, dark)
    # long white roof floating above the west stand
    c.fill_rect(x0 + 3, base - 10, x0 + width - 6, base - 8, white)
    c.line(x0 + 3, base - 10, x0 + width - 6, base - 10, dark)
    for sx in range(x0 + 5, x0 + width - 7, 5):
        c.line(sx, base - 8, sx, base - 6, dark)


def draw_pretoria_city_hall(c, x, base):
    """Pretoria City Hall: the neo-classical civic pile — columned
    portico, clock tower with copper cap."""
    cream = rgb(224, 214, 192)
    dark = rgb(180, 170, 150)
    copper = rgb(108, 148, 122)
    width = 18
    x0 = x - width // 2
    c.fill_rect(x0, base - 8, x0 + width, base, cream)
    for px in range(x0 + 1, x0 + width, 3):
        c.line(px, base - 6, px, base, dark)
    c.fill_rect(x - 1, base - 4, x + 1, base, INK)
    # clock tower
    c.fill_rect(x - 1, base - 13, x + 1, base - 8, cream)
    c.line(x - 1, base - 13, x - 1, base - 8, dark)
    c.fill_circle(x, base - 11, 1, INK)
    c.set(x, base - 11, cream)
    c.fill_poly([(x - 2, base - 13), (x, base - 16), (x + 2, base - 13)], copper)
    c.line(x, base - 16, x, base - 18, GOLD)


LANDMARKS = [
    ("union-buildings", draw_union_buildings, 20),
    ("voortrekker-monument", draw_voortrekker, 56),
    ("church-square-pretoria", draw_church_square, 94),
    ("loftus-versfeld-stadium", draw_loftus, 130),
    ("pretoria-city-hall", draw_pretoria_city_hall, 162),
]
