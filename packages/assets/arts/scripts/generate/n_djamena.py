"""Bespoke landmark portraits for N'Djamena — one file per city so
parallel authoring never contends over the monolith.
"""

from generate.landmark_kit import GOLD, INK, paint_dome, rgb


CITY_ID = "n-djamena"


def draw_grand_mosque_ndjamena(c, x, base):
    """Grand Mosque of N'Djamena: the sahelian grand mosque — white
    modernist prayer hall, large dome, twin square minarets."""
    white = rgb(240, 238, 232)
    dark = rgb(194, 192, 186)
    green = rgb(74, 130, 86)
    c.fill_rect(x - 9, base - 6, x + 9, base, white)
    c.line(x - 9, base - 6, x + 9, base - 6, dark)
    paint_dome(c, x, base - 6, 4, green)
    for wx in range(x - 7, x + 8, 3):
        c.fill_rect(wx, base - 4, wx, base - 2, INK)
    for tx in (x - 11, x + 10):
        c.fill_rect(tx - 1, base - 12, tx + 1, base, white)
        c.line(tx - 1, base - 12, tx - 1, base, dark)
        c.fill_rect(tx - 2, base - 13, tx + 2, base - 12, white)
        c.fill_poly([(tx - 2, base - 13), (tx, base - 16), (tx + 2, base - 13)], green)


def draw_ndjamena_cathedral(c, x, base):
    """N'Djamena Cathedral — Notre-Dame de la Paix: the catholic
    cathedral — white gabled nave, small twin towers."""
    white = rgb(238, 236, 230)
    dark = rgb(192, 190, 184)
    slate = rgb(98, 102, 110)
    for tx in (x - 8, x + 4):
        c.fill_rect(tx, base - 10, tx + 3, base, white)
        c.line(tx, base - 10, tx, base, dark)
        c.fill_rect(tx + 1, base - 7, tx + 2, base - 5, INK)
        c.fill_poly([(tx - 1, base - 10), (tx + 1, base - 13), (tx + 4, base - 10)], slate)
    c.fill_rect(x - 5, base - 8, x + 4, base, white)
    c.fill_poly([(x - 5, base - 8), (x, base - 11), (x + 4, base - 8)], slate)
    c.fill_rect(x - 1, base - 2, x + 1, base, rgb(64, 48, 34))


def draw_chad_museum(c, x, base):
    """National Museum of Chad: the white modernist block — long low
    exhibition hall on a raised plinth, deep brise-soleil concrete grilles,
    flat parasol roof."""
    white = rgb(238, 236, 228)
    dark = rgb(190, 186, 178)
    width = 18
    x0 = x - width // 2
    # raised plinth
    c.fill_rect(x0, base - 1, x0 + width, base, dark)
    # long low hall
    c.fill_rect(x0 + 1, base - 5, x0 + width - 1, base - 1, white)
    c.line(x0 + 1, base - 5, x0 + width - 1, base - 5, dark)
    # brise-soleil grilles — deep vertical concrete fins
    for px in range(x0 + 2, x0 + width - 1, 3):
        c.line(px, base - 5, px, base - 1, dark)
    # flat parasol roof — floating slab wider than the hall
    c.fill_rect(x0 - 1, base - 7, x0 + width + 1, base - 6, white)
    c.line(x0 - 1, base - 7, x0 + width + 1, base - 7, dark)

def draw_idriss_deby_stadium(c, x, base):
    """Stade Idriss Déby: the renovated national omnisports arena — white ring
    with alternating canopy panels, blue seat band, athletic track apron."""
    white = rgb(232, 234, 236)
    dark = rgb(178, 180, 184)
    blue = rgb(70, 110, 170)
    track = rgb(196, 120, 70)
    width = 24
    x0 = x - width // 2
    # ochre track apron
    c.fill_rect(x0, base - 1, x0 + width, base, track)
    # the ring with a blue seat band
    c.fill_rect(x0 + 2, base - 5, x0 + width - 2, base - 1, white)
    c.line(x0 + 2, base - 5, x0 + width - 2, base - 5, dark)
    c.line(x0 + 2, base - 3, x0 + width - 2, base - 3, blue)
    # alternating canopy panels — raised rectangle teeth around the rim
    for px in range(x0 + 3, x0 + width - 2, 4):
        c.fill_rect(px, base - 7, px + 2, base - 5, white)
        c.line(px, base - 7, px + 2, base - 7, dark)

def draw_monument_nation(c, x, base):
    """Monument de la Nation, N'Djamena: the national monument — the
    angular stone arch of converging pillars, chadian star above."""
    stone = rgb(208, 196, 172)
    dark = rgb(164, 152, 130)
    # converging pillars — the arch of two leaning masses meeting
    c.fill_poly([(x - 6, base), (x - 4, base - 10), (x - 1, base - 13), (x - 3, base)], stone)
    c.fill_poly([(x + 3, base), (x + 1, base - 13), (x + 4, base - 10), (x + 6, base)], stone)
    c.line(x - 4, base - 10, x - 1, base - 13, dark)
    c.line(x + 1, base - 13, x + 4, base - 10, dark)
    # the connecting lintel + star
    c.fill_rect(x - 1, base - 13, x + 1, base - 12, stone)
    c.set(x, base - 14, GOLD)


LANDMARKS = [
    ("grand-mosque-of-n-djamena", draw_grand_mosque_ndjamena, 20),
    ("n-djamena-cathedral", draw_ndjamena_cathedral, 56),
    ("national-museum-of-chad", draw_chad_museum, 94),
    ("stade-idriss-deby", draw_idriss_deby_stadium, 130),
    ("monument-de-la-nation", draw_monument_nation, 162),
]
