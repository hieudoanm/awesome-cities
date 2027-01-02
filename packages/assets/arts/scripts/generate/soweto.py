"""Bespoke landmark portraits for Soweto — one file per city so parallel
authoring never contends over the monolith.
"""

from generate.landmark_kit import GOLD, INK, rgb


CITY_ID = "soweto"


def draw_orlando_towers(c, x, base):
    """Orlando Towers: the painted cooling towers — the twin power
    station giants covered in murals, now the bungee-jump landmark,
    soweto's unmistakable silhouette."""
    mural1 = rgb(208, 120, 80)
    mural2 = rgb(96, 150, 170)
    dark1 = rgb(168, 92, 58)
    dark2 = rgb(74, 120, 140)
    # twin hyperboloid cooling towers — wide base, narrow waist, flared lip
    for (tx, col, dk) in ((x - 5, mural1, dark1), (x + 5, mural2, dark2)):
        c.fill_poly([(tx - 3, base), (tx - 2, base - 8), (tx - 1, base - 13), (tx + 1, base - 13), (tx + 2, base - 8), (tx + 3, base)], col)
        # flared lip
        c.fill_rect(tx - 2, base - 14, tx + 2, base - 13, col)
        c.line(tx - 2, base - 14, tx + 2, base - 14, dk)
        # mural bands — the painted artwork
        c.line(tx - 2, base - 4, tx + 2, base - 4, dk)
        c.line(tx - 1, base - 8, tx + 1, base - 8, dk)


def draw_hector_pieterson(c, x, base):
    """Hector Pieterson Memorial: the 1976 uprising memorial — the
    angular stone walls framing the remembrance court, the small
    memorial flame."""
    stone = rgb(190, 176, 156)
    dark = rgb(152, 140, 122)
    flame = rgb(230, 130, 60)
    # angular flanking walls — the memorial's folded planes
    c.fill_poly([(x - 9, base), (x - 8, base - 6), (x - 4, base - 7), (x - 5, base)], stone)
    c.fill_poly([(x + 5, base), (x + 4, base - 7), (x + 8, base - 6), (x + 9, base)], stone)
    c.line(x - 8, base - 6, x - 4, base - 7, dark)
    c.line(x + 4, base - 7, x + 8, base - 6, dark)
    # the central court — the low memorial cube + flame
    c.fill_rect(x - 1, base - 3, x + 1, base, stone)
    c.line(x - 1, base - 3, x + 1, base - 3, dark)
    c.fill_poly([(x - 1, base - 3), (x, base - 5), (x, base - 3)], flame)


def draw_regina_mundi(c, x, base):
    """Regina Mundi Church: Soweto's struggle-era sanctuary — austere red-brick
    hall with a dark pitched roof, simple cross and deep rectangular windows."""
    brick = rgb(154, 70, 48)
    roof = rgb(72, 62, 54)
    cream = rgb(226, 204, 154)
    c.fill_rect(x - 11, base - 9, x + 11, base, brick)
    c.fill_poly([(x - 13, base - 9), (x, base - 16), (x + 13, base - 9)], roof)
    # plain brick west front with tall narrow windows
    for wx in (x - 7, x - 3, x + 3, x + 7):
        c.fill_rect(wx, base - 7, wx + 1, base - 2, INK)
    c.fill_rect(x - 2, base - 7, x + 2, base, INK)
    c.fill_rect(x - 3, base - 13, x + 3, base - 9, brick)
    c.line(x, base - 16, x, base - 21, cream)
    c.line(x - 2, base - 19, x + 2, base - 19, cream)

def draw_fnb_stadium(c, x, base):
    """FNB Stadium — Soccer City, the Calabash: the 2010 world cup final
    bowl — the great african-pot silhouette, earthen cladding bands."""
    earth1 = rgb(188, 140, 96)
    earth2 = rgb(158, 110, 72)
    dark = rgb(122, 84, 54)
    white = rgb(230, 232, 234)
    width = 26
    x0 = x - width // 2
    # the calabash — a swollen pot profile, wider at the belly
    c.fill_poly([(x0 + 3, base), (x0 + 1, base - 5), (x0 + 3, base - 9), (x0 + width - 3, base - 9), (x0 + width - 1, base - 5), (x0 + width - 3, base)], earth1)
    # earthen cladding bands — the pot's stripes
    for by in (base - 2, base - 4, base - 6):
        inset = 1 if by == base - 4 else 2
        c.line(x0 + inset, by, x0 + width - inset, by, earth2)
    # the open bowl rim + white roof edge
    c.fill_ellipse(x, base - 9, width // 2 - 3, 1, rgb(96, 102, 112))
    c.line(x0 + 3, base - 9, x0 + width - 3, base - 9, white)


def draw_vilakazi_street(c, x, base):
    """Vilakazi Street Museum — Mandela House: the little brick
    matchbox house where mandela lived — the humble four-roomed
    township home, two nobel laureates' street."""
    brick = rgb(170, 104, 70)
    dark = rgb(134, 78, 52)
    iron = rgb(150, 128, 100)
    # the matchbox house — small single-storey brick cottage
    c.fill_rect(x - 6, base - 5, x + 6, base, brick)
    c.line(x - 6, base - 5, x - 6, base, dark)
    c.line(x + 6, base - 5, x + 6, base, dark)
    # hipped corrugated roof — the township profile
    c.fill_poly([(x - 7, base - 5), (x - 4, base - 8), (x + 4, base - 8), (x + 7, base - 5)], iron)
    c.line(x - 7, base - 5, x - 4, base - 8, dark)
    # front door + windows — the modest facade
    c.fill_rect(x - 1, base - 3, x + 1, base, rgb(80, 60, 42))
    c.fill_rect(x - 4, base - 3, x - 2, base - 1, rgb(100, 128, 148))
    c.fill_rect(x + 2, base - 3, x + 4, base - 1, rgb(100, 128, 148))
    # small chimney
    c.fill_rect(x + 3, base - 9, x + 4, base - 7, brick)


LANDMARKS = [
    ("orlando-towers", draw_orlando_towers, 20),
    ("hector-pieterson-memorial", draw_hector_pieterson, 56),
    ("regina-mundi-church", draw_regina_mundi, 94),
    ("fnb-stadium", draw_fnb_stadium, 130),
    ("vilakazi-street-museum", draw_vilakazi_street, 162),
]
