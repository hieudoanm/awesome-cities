"""Bespoke landmark portraits for Dodoma — one file per city so parallel
authoring never contends over the monolith.
"""

from generate.landmark_kit import GOLD, INK, paint_dome, paint_minaret, rgb


CITY_ID = "dodoma"


def draw_dodoma_cathedral(c, x, base):
    """Dodoma Cathedral — St Paul of the Cross: the angular modernist
    church — steep triangular profile, slit windows."""
    concrete = rgb(214, 208, 198)
    dark = rgb(170, 164, 154)
    # steep triangular nave — the modernist A-profile
    c.fill_poly([(x - 7, base), (x - 6, base - 8), (x, base - 14), (x + 6, base - 8), (x + 7, base)], concrete)
    c.line(x - 6, base - 8, x, base - 14, dark)
    c.line(x, base - 14, x + 6, base - 8, dark)
    # slit windows down the slope
    for i in range(3):
        c.line(x - 4 + i, base - 4 - i, x - 3 + i, base - 6 - i, INK)
    c.fill_rect(x - 1, base - 2, x + 1, base, rgb(66, 54, 42))


def draw_gaddafi_mosque_dodoma(c, x, base):
    """Gaddafi Mosque, Dodoma: the grand pink-toned mosque — huge dome,
    four corner pinnacles, towering minaret."""
    rose = rgb(226, 192, 168)
    dark = rgb(182, 148, 126)
    cream = rgb(240, 234, 224)
    c.fill_rect(x - 8, base - 7, x + 8, base, rose)
    # the huge dome
    c.fill_ellipse(x, base - 7, 5, 3, cream)
    c.line(x, base - 10, x, base - 12, GOLD)
    # corner pinnacles
    for px in (x - 8, x + 7):
        c.fill_poly([(px, base - 7), (px + 1, base - 9), (px + 2, base - 7)], cream)
    # towering minaret
    tx = x + 11
    c.fill_rect(tx, base - 16, tx + 1, base, rose)
    c.line(tx, base - 16, tx, base, dark)
    c.fill_rect(tx - 1, base - 12, tx + 2, base - 11, dark)
    c.fill_poly([(tx - 1, base - 16), (tx, base - 19), (tx + 2, base - 16)], rgb(100, 104, 112))
    c.line(tx, base - 19, tx, base - 21, GOLD)


def draw_bunge(c, x, base):
    """Bunge — the Tanzanian Parliament: the circular debating chamber
    complex — white administrative slab, drum-like chamber, flag."""
    white = rgb(234, 232, 226)
    dark = rgb(188, 186, 180)
    # administrative slab
    c.fill_rect(x - 10, base - 8, x - 1, base, white)
    c.line(x - 10, base - 8, x - 1, base - 8, dark)
    for wy in range(base - 2, base - 8, -2):
        c.line(x - 10, wy, x - 1, wy, dark)
    # the circular chamber drum
    c.fill_rect(x + 2, base - 4, x + 10, base, white)
    c.fill_ellipse(x + 6, base - 4, 4, 2, white)
    c.line(x + 2, base - 4, x + 10, base - 4, dark)
    # flag
    c.line(x + 6, base - 6, x + 6, base - 11, rgb(110, 110, 110))
    c.fill_rect(x + 6, base - 11, x + 8, base - 10, rgb(72, 148, 90))


def draw_jamhuri_stadium(c, x, base):
    """Jamhuri Stadium, Dodoma: the republic bowl — continuous ring,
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


def draw_dodoma_museum(c, x, base):
    """Dodoma Museum: the regional museum — long low hall, hipped iron
    roof, deep veranda."""
    cream = rgb(228, 218, 198)
    dark = rgb(184, 174, 154)
    iron = rgb(148, 128, 100)
    width = 18
    x0 = x - width // 2
    c.fill_rect(x0, base - 6, x0 + width, base, cream)
    for px in range(x0 + 1, x0 + width, 3):
        c.line(px, base - 4, px, base, dark)
    for wx in range(x0 + 2, x0 + width - 1, 4):
        c.fill_rect(wx, base - 4, wx + 1, base - 2, rgb(100, 128, 148))
    c.fill_poly([(x0 - 1, base - 6), (x0 + 3, base - 9), (x0 + width - 3, base - 9), (x0 + width + 1, base - 6)], iron)


LANDMARKS = [
    ("dodoma-cathedral", draw_dodoma_cathedral, 20),
    ("gaddafi-mosque-dodoma", draw_gaddafi_mosque_dodoma, 56),
    ("bunge-parliament-tanzania", draw_bunge, 94),
    ("jamhuri-stadium-dodoma", draw_jamhuri_stadium, 130),
    ("dodoma-museum", draw_dodoma_museum, 162),
]
