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
    """Djibouti Port Lighthouse: the active harbor light — a straight white
    cylindrical concrete tower on a square base with a black lantern."""
    white = rgb(236, 236, 228)
    dark = rgb(158, 158, 150)
    black = rgb(42, 46, 48)
    water = rgb(78, 122, 154)
    c.fill_rect(x - 8, base - 1, x + 8, base, water)
    c.fill_rect(x - 3, base - 3, x + 3, base - 1, dark)
    c.fill_rect(x - 2, base - 13, x + 2, base - 3, white)
    c.line(x - 2, base - 13, x - 2, base - 3, dark)
    c.line(x + 2, base - 13, x + 2, base - 3, dark)
    for yy in (base - 10, base - 7, base - 4):
        c.line(x - 2, yy, x + 2, yy, dark)
    c.fill_rect(x - 3, base - 14, x + 3, base - 13, dark)
    c.fill_rect(x - 2, base - 16, x + 2, base - 14, black)
    c.fill_poly([(x - 2, base - 16), (x, base - 18), (x + 2, base - 16)], black)


def draw_stade_du_ville(c, x, base):
    """Stade du Ville: Djibouti's Chinese-assisted national ground — two simple
    stands, one covered, around the artificial pitch and eight-lane track."""
    concrete = rgb(188, 180, 160)
    dark = rgb(120, 112, 96)
    track = rgb(166, 82, 52)
    turf = rgb(58, 136, 78)
    white = rgb(222, 218, 204)
    c.fill_ellipse(x, base - 3, 14, 5, track)
    c.fill_ellipse(x, base - 3, 10, 3, turf)
    c.fill_rect(x - 13, base - 6, x - 4, base - 3, concrete)
    c.fill_rect(x + 4, base - 6, x + 13, base - 3, concrete)
    c.fill_rect(x - 12, base - 9, x - 4, base - 7, concrete)
    c.fill_poly([(x - 13, base - 9), (x - 8, base - 11), (x - 3, base - 9)], white)
    c.line(x - 13, base - 9, x - 3, base - 9, dark)
    for px in range(x - 11, x - 4, 2):
        c.line(px, base - 6, px, base - 3, dark)
    for px in (x - 15, x + 15):
        c.line(px, base, px, base - 10, dark)
        c.fill_rect(px - 1, base - 11, px + 1, base - 10, rgb(226, 224, 202))

LANDMARKS = [
    ("hamoudi-mosque", draw_hamoudi, 20),
    ("djibouti-cathedral", draw_djibouti_cathedral, 56),
    ("people-s-palace-djibouti", draw_peoples_palace, 94),
    ("djibouti-port-lighthouse", draw_djibouti_lighthouse, 130),
    ("stade-du-ville", draw_stade_du_ville, 162),
]
