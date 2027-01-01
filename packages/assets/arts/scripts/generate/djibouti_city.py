"""Bespoke landmark portraits for Djibouti City — one file per city so
parallel authoring never contends over the monolith.
"""

from generate.landmark_kit import GOLD, INK, paint_dome, paint_minaret, rgb


CITY_ID = "djibouti-city"


def draw_hamoudi(c, x, base):
    """Hamoudi Mosque: the whitewashed landmark of the african quarter —
    square prayer hall, single square-section minaret, green cap."""
    white = rgb(240, 238, 232)
    dark = rgb(194, 192, 186)
    green = rgb(74, 130, 86)
    c.fill_rect(x - 7, base - 6, x + 7, base, white)
    c.line(x - 7, base - 6, x + 7, base - 6, dark)
    # arched openings
    for wx in range(x - 5, x + 6, 3):
        c.fill_rect(wx, base - 4, wx, base - 2, INK)
    # the square-section minaret — the mosque's signature tower
    tx = x + 9
    c.fill_rect(tx - 1, base - 13, tx + 1, base, white)
    c.line(tx - 1, base - 13, tx - 1, base, dark)
    # balcony + green cap
    c.fill_rect(tx - 2, base - 11, tx + 2, base - 10, dark)
    c.fill_poly([(tx - 2, base - 13), (tx, base - 17), (tx + 2, base - 13)], green)
    c.line(tx, base - 17, tx, base - 19, GOLD)
    # small dome
    paint_dome(c, x, base - 6, 3, green)


def draw_djibouti_cathedral(c, x, base):
    """Djibouti Cathedral — Notre-Dame du Bon-Pasteur: the white
    modernist catholic cathedral — curved concrete shell, small tower."""
    white = rgb(238, 236, 230)
    dark = rgb(192, 190, 184)
    # curved concrete shell — parabolic sweep
    c.fill_poly([(x - 7, base), (x - 5, base - 9), (x - 2, base - 11), (x + 2, base - 11), (x + 5, base - 9), (x + 7, base)], white)
    c.line(x - 7, base, x - 5, base - 9, dark)
    c.line(x + 5, base - 9, x + 7, base, dark)
    # slit windows
    for wx in range(x - 4, x + 5, 3):
        c.line(wx, base - 4, wx, base - 7, INK)
    # small campanile
    c.fill_rect(x + 8, base - 9, x + 9, base, white)
    c.fill_rect(x + 8, base - 7, x + 9, base - 6, INK)
    c.line(x + 8, base - 9, x + 9, base - 9, dark)


def draw_peoples_palace(c, x, base):
    """People's Palace, Djibouti: the national assembly hall —
    monumental white mass, deep entry colonnade, flag crowning."""
    white = rgb(236, 234, 228)
    dark = rgb(190, 188, 182)
    width = 20
    x0 = x - width // 2
    c.fill_rect(x0, base - 8, x0 + width, base, white)
    c.fill_rect(x0 - 1, base - 9, x0 + width + 1, base - 8, white)
    c.line(x0 - 1, base - 9, x0 + width + 1, base - 9, dark)
    # deep entry colonnade
    for px in range(x0 + 2, x0 + width - 1, 3):
        c.line(px, base - 6, px, base, dark)
    c.fill_rect(x - 1, base - 4, x + 1, base, INK)
    # flag
    c.line(x, base - 9, x, base - 13, rgb(110, 110, 110))
    c.fill_rect(x, base - 13, x + 2, base - 12, rgb(88, 136, 190))


def draw_djibouti_lighthouse(c, x, base):
    """Djibouti Port Lighthouse: the harbor light — white tapering
    tower, red lantern room, gulf of tadjoura backdrop."""
    white = rgb(238, 238, 234)
    dark = rgb(192, 192, 188)
    red = rgb(190, 76, 56)
    water = rgb(96, 132, 164)
    # water at the base
    c.fill_rect(x - 7, base - 1, x + 7, base, water)
    # tapering tower
    c.fill_poly([(x - 2, base), (x - 1, base - 12), (x + 1, base - 12), (x + 2, base)], white)
    c.line(x - 2, base, x - 1, base - 12, dark)
    c.line(x + 2, base, x + 1, base - 12, dark)
    # gallery + red lantern room
    c.fill_rect(x - 2, base - 13, x + 2, base - 12, dark)
    c.fill_rect(x - 1, base - 15, x + 1, base - 13, red)
    c.fill_poly([(x - 1, base - 15), (x, base - 17), (x + 1, base - 15)], rgb(88, 92, 100))


def draw_stade_du_ville(c, x, base):
    """Stade du Ville: the municipal bowl — continuous ring, simple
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


LANDMARKS = [
    ("hamoudi-mosque", draw_hamoudi, 20),
    ("djibouti-cathedral", draw_djibouti_cathedral, 56),
    ("people-s-palace-djibouti", draw_peoples_palace, 94),
    ("djibouti-port-lighthouse", draw_djibouti_lighthouse, 130),
    ("stade-du-ville", draw_stade_du_ville, 162),
]
