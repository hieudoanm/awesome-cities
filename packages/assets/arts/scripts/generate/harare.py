"""Bespoke landmark portraits for Harare — one file per city so parallel
authoring never contends over the monolith.
"""

from generate.landmark_kit import GOLD, INK, rgb


CITY_ID = "harare"


def draw_heroes_acre(c, x, base):
    """National Heroes' Acre: zimbabwe's liberation memorial — the great
    white stepped pyramid base, the eternal-flame tower rising above,
    flanked terraces."""
    white = rgb(236, 234, 228)
    dark = rgb(190, 188, 182)
    flame = rgb(230, 130, 60)
    # wide stepped terraces — the ceremonial base
    c.fill_rect(x - 10, base - 1, x + 10, base, white)
    c.fill_rect(x - 8, base - 3, x + 8, base - 1, white)
    c.fill_rect(x - 6, base - 5, x + 6, base - 3, white)
    c.line(x - 10, base - 1, x + 10, base - 1, dark)
    # the eternal-flame tower — the tall tapering pier
    c.fill_poly([(x - 2, base - 5), (x - 1, base - 16), (x + 1, base - 16), (x + 2, base - 5)], white)
    c.line(x - 2, base - 5, x - 1, base - 16, dark)
    c.line(x + 2, base - 5, x + 1, base - 16, dark)
    # the flame at the crown
    c.fill_poly([(x - 1, base - 16), (x, base - 20), (x + 1, base - 16)], flame)


def draw_anglican_cathedral_harare(c, x, base):
    """Anglican Cathedral of St Mary and All Saints: the stone gothic
    cathedral — square crenellated tower, buttressed nave."""
    stone = rgb(210, 198, 176)
    dark = rgb(166, 154, 134)
    slate = rgb(98, 102, 110)
    # crenellated square tower
    tx = x - 8
    c.fill_rect(tx, base - 12, tx + 3, base, stone)
    c.line(tx, base - 12, tx, base, dark)
    # crenellation
    for cx in range(tx, tx + 4):
        if (cx - tx) % 2 == 0:
            c.set(cx, base - 13, stone)
    c.fill_rect(tx + 1, base - 9, tx + 2, base - 7, INK)
    # buttressed nave
    c.fill_rect(x - 5, base - 8, x + 7, base, stone)
    c.fill_poly([(x - 5, base - 8), (x + 1, base - 12), (x + 7, base - 8)], slate)
    for bx in range(x - 4, x + 7, 3):
        c.fill_rect(bx, base - 5, bx, base, dark)
    c.fill_circle(x + 1, base - 6, 1, rgb(100, 130, 168))


def draw_kopje_monument(c, x, base):
    """Kopje Monument: the granite kopje — the natural balancing rocks,
    the memorial plaque at the historic hill."""
    granite = rgb(150, 144, 136)
    dark = rgb(118, 112, 104)
    # stacked balancing boulders — the kopje's silhouette
    c.fill_ellipse(x - 4, base - 2, 5, 2, granite)
    c.fill_ellipse(x + 4, base - 2, 4, 2, dark)
    c.fill_ellipse(x, base - 5, 4, 3, granite)
    c.fill_ellipse(x + 1, base - 8, 3, 2, dark)
    # the balancing topmost rock
    c.fill_ellipse(x, base - 11, 2, 1, granite)


def draw_zim_sports_stadium(c, x, base):
    """National Sports Stadium: the chinese-built 1987 colossus west of the
    kopje — vast open concrete bowl of 31 bays, one roofed main grandstand,
    tall floodlight pylons."""
    concrete = rgb(198, 194, 186)
    dark = rgb(148, 146, 140)
    green = rgb(90, 148, 88)
    rust = rgb(188, 106, 62)
    width = 28
    x0 = x - width // 2
    # the open bowl with bay rhythm
    c.fill_rect(x0 + 2, base - 5, x0 + width - 2, base, concrete)
    for bx in range(x0 + 3, x0 + width - 3, 3):
        c.line(bx, base - 5, bx, base, dark)
    # rust tartan track and pitch
    c.fill_rect(x - 7, base - 4, x + 7, base - 1, rust)
    c.fill_rect(x - 5, base - 3, x + 5, base - 1, green)
    # the one long roofed grandstand slab
    c.fill_rect(x - 8, base - 8, x + 8, base - 7, concrete)
    c.line(x - 8, base - 8, x + 8, base - 8, dark)
    # four tall floodlight pylons at the corners
    for fx in (x - 13, x - 6, x + 6, x + 13):
        c.line(fx, base - 4, fx, base - 13, dark)
        c.fill_rect(fx - 1, base - 14, fx + 1, base - 13, rgb(226, 226, 220))


def draw_harare_museum(c, x, base):
    """Zimbabwe Museum of Human Sciences: the modernist rotunda —
    circular drum hall, shallow conical cap."""
    cream = rgb(226, 220, 206)
    dark = rgb(180, 174, 160)
    # circular drum
    c.fill_rect(x - 7, base - 5, x + 7, base, cream)
    c.line(x - 7, base - 5, x + 7, base - 5, dark)
    # slit windows ringing the drum
    for wx in range(x - 5, x + 6, 3):
        c.line(wx, base - 2, wx, base - 4, INK)
    # shallow conical cap
    c.fill_poly([(x - 8, base - 5), (x, base - 9), (x + 8, base - 5)], rgb(148, 128, 100))
    c.line(x - 8, base - 5, x, base - 9, dark)


LANDMARKS = [
    ("national-heroes-acre", draw_heroes_acre, 20),
    ("anglican-cathedral-harare", draw_anglican_cathedral_harare, 56),
    ("kopje-monument", draw_kopje_monument, 94),
    ("national-sports-stadium-zimbabwe", draw_zim_sports_stadium, 130),
    ("harare-museum", draw_harare_museum, 162),
]
