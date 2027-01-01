"""Bespoke landmark portraits for Conakry — one file per city so parallel
authoring never contends over the monolith.
"""

from generate.landmark_kit import GOLD, INK, paint_dome, rgb


CITY_ID = "conakry"


def draw_conakry_grand_mosque(c, x, base):
    """Grand Mosque of Conakry — Fayçal: the vast white edifice — broad
    golden dome, four corner minarets, wide arcaded frontage."""
    white = rgb(240, 238, 232)
    dark = rgb(194, 192, 186)
    # wide arcaded frontage
    c.fill_rect(x - 10, base - 6, x + 10, base, white)
    for ax in range(x - 9, x + 9, 2):
        c.fill_rect(ax, base - 4, ax, base, rgb(84, 72, 58))
    # broad golden dome — the signature
    paint_dome(c, x, base - 6, 4, GOLD, rgb(190, 142, 40))
    c.line(x, base - 10, x, base - 12, GOLD)
    # corner minarets
    for tx in (x - 12, x + 11):
        c.fill_rect(tx, base - 14, tx + 1, base, white)
        c.fill_rect(tx - 1, base - 10, tx + 2, base - 9, dark)
        c.fill_poly([(tx - 1, base - 14), (tx, base - 17), (tx + 2, base - 14)], rgb(100, 104, 112))
        c.line(tx, base - 17, tx, base - 19, GOLD)


def draw_st_mary_conakry(c, x, base):
    """Cathedral of St Mary, Conakry: the yellow-and-white mission
    cathedral — twin towers, rose window, palms."""
    yellow = rgb(224, 196, 128)
    cream = rgb(240, 236, 220)
    dark = rgb(180, 154, 96)
    slate = rgb(100, 104, 112)
    # twin towers
    for tx in (x - 8, x + 4):
        c.fill_rect(tx, base - 12, tx + 3, base, yellow)
        c.line(tx, base - 12, tx, base, dark)
        c.line(tx + 3, base - 12, tx + 3, base, dark)
        c.fill_rect(tx + 1, base - 9, tx + 2, base - 7, INK)
        c.fill_poly([(tx - 1, base - 12), (tx + 1, base - 15), (tx + 4, base - 12)], slate)
    # facade
    c.fill_rect(x - 5, base - 8, x + 4, base, cream)
    c.fill_poly([(x - 5, base - 8), (x, base - 11), (x + 4, base - 8)], slate)
    c.fill_circle(x, base - 5, 1, rgb(100, 130, 168))
    c.fill_rect(x - 1, base - 2, x + 1, base, rgb(70, 58, 44))


def draw_monument_22_novembre(c, x, base):
    """Monument du 22 Novembre: the independence memorial — tall white
    obelisk on a stepped octagonal base."""
    white = rgb(234, 232, 226)
    dark = rgb(188, 186, 180)
    # stepped octagonal base
    c.fill_ellipse(x, base - 1, 6, 2, white)
    c.fill_rect(x - 4, base - 3, x + 4, base - 1, white)
    c.line(x - 4, base - 3, x + 4, base - 3, dark)
    # obelisk — tapering four-sided shaft
    c.fill_poly([(x - 2, base - 3), (x - 1, base - 17), (x + 1, base - 17), (x + 2, base - 3)], white)
    c.line(x - 2, base - 3, x - 1, base - 17, dark)
    c.line(x + 2, base - 3, x + 1, base - 17, dark)
    # pyramidal tip
    c.fill_poly([(x - 1, base - 17), (x, base - 20), (x + 1, base - 17)], white)
    c.set(x, base - 21, GOLD)


def draw_28_septembre(c, x, base):
    """Stade du 28 Septembre: the national bowl — continuous ring,
    cantilevered main-stand roof."""
    concrete = rgb(198, 196, 190)
    dark = rgb(158, 156, 150)
    width = 26
    x0 = x - width // 2
    c.fill_rect(x0 + 2, base - 5, x0 + width - 2, base, concrete)
    c.fill_rect(x0 + 4, base - 7, x0 + width - 4, base - 5, rgb(94, 100, 110))
    c.line(x0 + 2, base - 2, x0 + width - 2, base - 2, dark)
    c.fill_rect(x - 7, base - 10, x + 7, base - 9, concrete)
    c.line(x - 7, base - 10, x + 7, base - 10, dark)


def draw_guinea_museum(c, x, base):
    """National Museum of Guinea: the Sandervalia collection house —
    colonial-era building, wide veranda, hip roof."""
    cream = rgb(226, 216, 196)
    dark = rgb(182, 172, 152)
    terra = rgb(168, 98, 70)
    width = 18
    x0 = x - width // 2
    c.fill_rect(x0, base - 6, x0 + width, base, cream)
    for px in range(x0 + 1, x0 + width, 3):
        c.line(px, base - 4, px, base, dark)
    for wx in range(x0 + 2, x0 + width - 1, 4):
        c.fill_rect(wx, base - 4, wx + 1, base - 2, rgb(100, 128, 148))
    c.fill_poly([(x0 - 1, base - 6), (x0 + 2, base - 9), (x0 + width - 2, base - 9), (x0 + width + 1, base - 6)], terra)
    c.line(x0 - 1, base - 6, x0 + 2, base - 9, dark)


LANDMARKS = [
    ("grand-mosque-of-conakry", draw_conakry_grand_mosque, 20),
    ("cathedral-of-st-mary-conakry", draw_st_mary_conakry, 56),
    ("monument-du-22-novembre", draw_monument_22_novembre, 94),
    ("stade-du-28-septembre", draw_28_septembre, 130),
    ("national-museum-guinea", draw_guinea_museum, 162),
]
