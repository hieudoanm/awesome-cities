"""Bespoke landmark portraits for Kayseri — one file per city so parallel
authoring never contends over the monolith.
"""

from generate.landmark_kit import GOLD, INK, rgb


CITY_ID = "kayseri"


def draw_kayseri_castle(c, x, base):
    """Kayseri Castle: the black basalt citadel of the cappadocian
    plain — massive dark stone walls, drum towers, erciyes looming."""
    basalt = rgb(96, 92, 88)
    dark = rgb(72, 68, 66)
    width = 16
    x0 = x - width // 2
    # the dark basalt curtain — squat massive mass
    c.fill_rect(x0, base - 6, x0 + width, base, basalt)
    c.line(x0, base - 6, x0 + width, base - 6, dark)
    # crenellation
    for cx in range(x0 + 1, x0 + width, 2):
        c.set(cx, base - 7, basalt)
    # drum towers at the corners
    for tx in (x0 - 1, x0 + width - 2):
        c.fill_rect(tx, base - 9, tx + 2, base, basalt)
        c.line(tx, base - 9, tx, base, dark)
        for cx in range(tx, tx + 3, 2):
            c.set(cx, base - 10, basalt)
    # deep gate void
    c.fill_rect(x - 1, base - 3, x + 1, base, INK)


def draw_hunat_mosque(c, x, base):
    """Hunat Hatun Mosque: the seljuk complex — long stone hall,
    domed mescit, the octagonal turbesi tomb tower, slim minaret."""
    stone = rgb(216, 202, 176)
    dark = rgb(174, 160, 136)
    lead = rgb(110, 116, 124)
    # the long seljuk hall
    c.fill_rect(x - 8, base - 5, x + 3, base, stone)
    c.line(x - 8, base - 5, x + 3, base - 5, dark)
    c.fill_ellipse(x - 5, base - 5, 1, 1, lead)
    c.fill_ellipse(x - 1, base - 5, 1, 1, lead)
    for wx in range(x - 6, x + 3, 3):
        c.fill_rect(wx, base - 3, wx, base - 1, INK)
    # the octagonal turbesi — the tomb tower
    tx = x + 5
    c.fill_poly([(tx, base), (tx - 1, base - 5), (tx, base - 6), (tx + 2, base - 6), (tx + 3, base - 5), (tx + 2, base)], stone)
    c.fill_poly([(tx - 1, base - 6), (tx + 1, base - 8), (tx + 3, base - 6)], rgb(100, 104, 112))
    # slim minaret
    mx = x - 9
    c.fill_rect(mx, base - 12, mx + 1, base, stone)
    c.fill_rect(mx - 1, base - 9, mx + 2, base - 8, dark)
    c.fill_poly([(mx - 1, base - 12), (mx, base - 15), (mx + 2, base - 12)], lead)


def draw_doner_minaret(c, x, base):
    """Doner Minaret — the revolving minaret: the seljuk tomb tower,
    its conical cap seeming to rotate above the brick-coursed octagon."""
    stone = rgb(210, 194, 166)
    dark = rgb(168, 152, 126)
    brick = rgb(172, 96, 62)
    # octagonal shaft — stepped drawing
    c.fill_poly([(x - 2, base), (x - 3, base - 8), (x - 1, base - 10), (x + 1, base - 10), (x + 3, base - 8), (x + 2, base)], stone)
    c.line(x - 3, base - 8, x - 1, base - 10, dark)
    c.line(x + 1, base - 10, x + 3, base - 8, dark)
    # brick banding courses
    c.line(x - 3, base - 4, x + 3, base - 4, brick)
    c.line(x - 2, base - 7, x + 2, base - 7, brick)
    # blind arches on the shaft
    c.line(x, base - 9, x, base - 6, INK)
    # the conical cap — the rotating crown
    c.fill_poly([(x - 3, base - 10), (x, base - 15), (x + 3, base - 10)], rgb(100, 104, 112))
    c.line(x, base - 15, x, base - 17, GOLD)


def draw_kayseri_museum(c, x, base):
    """Kayseri Museum: the citadel's museum — low stone hall, hipped
    tile roof, deep arch entry."""
    cream = rgb(226, 216, 196)
    dark = rgb(182, 172, 152)
    terra = rgb(168, 98, 66)
    width = 16
    x0 = x - width // 2
    c.fill_rect(x0, base - 5, x0 + width, base, cream)
    for wx in range(x0 + 2, x0 + width - 1, 4):
        c.fill_rect(wx, base - 3, wx, base - 1, INK)
    c.fill_rect(x - 1, base - 3, x + 1, base, INK)
    c.fill_poly([(x0 - 1, base - 5), (x0 + 3, base - 8), (x0 + width - 3, base - 8), (x0 + width + 1, base - 5)], terra)


def draw_kadir_has_stadium(c, x, base):
    """Kadir Has Stadium: twin crescent shell roofs sweeping over the side
    stands — open behind both goals, the anatolian wave."""
    white = rgb(232, 234, 236)
    dark = rgb(178, 182, 186)
    red = rgb(200, 60, 50)
    width = 26
    x0 = x - width // 2
    # low ring wall — open at both ends
    c.fill_rect(x0 + 3, base - 4, x0 + width - 3, base, rgb(150, 154, 158))
    c.line(x0 + 3, base - 2, x0 + width - 3, base - 2, dark)
    # twin crescent roofs — one over each side stand, curving up at the ends
    c.fill_poly([(x0 + 3, base - 4), (x0 + 4, base - 9), (x0 + 12, base - 7), (x0 + 12, base - 4)], white)
    c.fill_poly([(x0 + width - 3, base - 4), (x0 + width - 4, base - 9), (x0 + width - 12, base - 7), (x0 + width - 12, base - 4)], white)
    c.line(x0 + 4, base - 9, x0 + 12, base - 7, dark)
    c.line(x0 + width - 4, base - 9, x0 + width - 12, base - 7, dark)
    # red seat flash — the kayserispor colour at the open end
    c.line(x0 + 12, base - 1, x0 + width - 12, base - 1, red)

LANDMARKS = [
    ("kayseri-castle", draw_kayseri_castle, 20),
    ("hunat-mosque", draw_hunat_mosque, 56),
    ("doner-minaret", draw_doner_minaret, 94),
    ("kayseri-museum", draw_kayseri_museum, 130),
    ("kadir-has-stadium", draw_kadir_has_stadium, 162),
]
