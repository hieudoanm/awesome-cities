"""Bespoke landmark portraits for Abuja — one file per city so parallel
authoring never contends over the monolith.
"""

from generate.landmark_kit import GOLD, INK, paint_dome, rgb


CITY_ID = "abuja"


def draw_national_mosque(c, x, base):
    """Nigerian National Mosque: the golden dome — four tall pencil
    minarets at the corners of the great golden-cupola'd prayer hall."""
    cream = rgb(228, 218, 196)
    dark = rgb(184, 172, 150)
    # wide prayer hall
    c.fill_rect(x - 8, base - 6, x + 8, base, cream)
    for ax in range(x - 6, x + 7, 3):
        c.fill_rect(ax, base - 4, ax + 1, base, rgb(84, 72, 58))
    # the great golden dome — the signature
    paint_dome(c, x, base - 6, 4, GOLD, rgb(190, 142, 40))
    c.line(x, base - 10, x, base - 12, GOLD)
    # four corner minarets — two visible tall pencils
    for tx in (x - 9, x + 7):
        c.fill_rect(tx, base - 15, tx + 1, base, cream)
        c.fill_rect(tx - 1, base - 11, tx + 2, base - 10, dark)
        c.fill_poly([(tx - 1, base - 15), (tx, base - 18), (tx + 2, base - 15)], rgb(100, 104, 112))
        c.line(tx, base - 18, tx, base - 20, GOLD)


def draw_christian_centre(c, x, base):
    """National Christian Centre: the white neo-gothic national church —
    steep gabled nave, tall central spire, modernist buttress fins."""
    white = rgb(238, 238, 234)
    dark = rgb(192, 192, 188)
    slate = rgb(100, 104, 112)
    # steep nave
    c.fill_rect(x - 8, base - 8, x + 8, base, white)
    c.fill_poly([(x - 8, base - 8), (x, base - 14), (x + 8, base - 8)], slate)
    # modernist buttress fins — angular verticals
    for bx in range(x - 8, x + 9, 4):
        c.line(bx, base - 1, bx, base - 6, dark)
    # tall central spire
    c.fill_poly([(x - 2, base - 14), (x, base - 24), (x + 2, base - 14)], white)
    c.line(x - 1, base - 14, x, base - 24, dark)
    c.line(x, base - 24, x, base - 26, GOLD)
    # lancet rows
    for wx in range(x - 4, x + 5, 3):
        c.line(wx, base - 2, wx, base - 5, INK)


def draw_aso_rock(c, x, base):
    """Aso Rock: the great monolith behind the presidency — massive
    rounded granite outcrop, vegetation-fringed base."""
    granite = rgb(148, 138, 126)
    dark = rgb(112, 104, 94)
    light = rgb(172, 162, 150)
    # massive rounded mass — broad dome of bare rock
    c.fill_ellipse(x, base - 3, 13, 6, granite)
    # striations — horizontal weathering lines
    for ly in range(base - 2, base - 7, -2):
        half = int(round(12 * (1 - (base - ly) / 8)))
        if half > 1:
            c.line(x - half, ly, x + half, ly, dark)
    # highlight on the crown
    c.fill_ellipse(x - 3, base - 7, 5, 2, light)
    # vegetation fringe at the base
    for vx in range(x - 12, x + 13, 4):
        c.set(vx, base, rgb(96, 130, 84))


def draw_zuma_rock(c, x, base):
    """Zuma Rock: the colossal monolith — sheer-sided granite inselberg,
    the faint face-like contours on its flank."""
    granite = rgb(142, 130, 118)
    dark = rgb(106, 96, 86)
    light = rgb(166, 154, 142)
    # sheer-sided monolith — tall rounded block
    c.fill_rect(x - 8, base - 14, x + 8, base, granite)
    c.fill_ellipse(x, base - 14, 8, 3, granite)
    # rounded top contour
    c.fill_ellipse(x, base - 15, 5, 2, light)
    # vertical weathering streaks
    for sx in range(x - 6, x + 7, 3):
        c.line(sx, base - 12, sx, base - 2, dark)
    # the face — two eye-shadow hollows
    c.set(x - 2, base - 10, dark)
    c.set(x + 2, base - 10, dark)


def draw_abiola_stadium(c, x, base):
    """Moshood Abiola National Stadium: the national bowl — sweeping
    continuous ring, dramatic white cantilevered roof ring."""
    white = rgb(228, 230, 232)
    dark = rgb(182, 186, 192)
    width = 28
    x0 = x - width // 2
    c.fill_rect(x0 + 2, base - 5, x0 + width - 2, base, rgb(96, 102, 112))
    c.fill_rect(x0 + 3, base - 4, x0 + width - 3, base, white)
    c.line(x0 + 3, base - 2, x0 + width - 3, base - 2, dark)
    c.fill_ellipse(x, base - 8, width // 2 - 1, 2, white)
    c.line(x0 + 2, base - 8, x0 + width - 2, base - 8, dark)
    for px in (x0 + 4, x0 + width - 4):
        c.line(px, base - 8, px, base - 4, dark)


LANDMARKS = [
    ("nigerian-national-mosque", draw_national_mosque, 20),
    ("national-christian-centre", draw_christian_centre, 56),
    ("aso-rock", draw_aso_rock, 94),
    ("zuma-rock", draw_zuma_rock, 130),
    ("moshood-abiola-national-stadium", draw_abiola_stadium, 162),
]
