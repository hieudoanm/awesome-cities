"""Bespoke landmark portraits for Asmara — one file per city so parallel
authoring never contends over the monolith.
"""

from generate.landmark_kit import GOLD, INK, paint_dome, paint_minaret, rgb


CITY_ID = "asmara"


def draw_asmara_cathedral(c, x, base):
    """Asmara Cathedral — Enda Mariam... no, the catholic cathedral of
    the incarnation: the red-brick romanesque-lombard masterpiece, the
    soaring freestanding campanile of stepped tiers."""
    brick = rgb(172, 100, 66)
    dark = rgb(136, 78, 52)
    white = rgb(234, 228, 216)
    # cathedral mass — romanesque facade
    c.fill_rect(x - 8, base - 9, x + 3, base, brick)
    c.fill_poly([(x - 8, base - 9), (x - 2, base - 13), (x + 3, base - 9)], brick)
    for wx in range(x - 6, x + 2, 3):
        c.line(wx, base - 2, wx, base - 5, INK)
    c.fill_circle(x - 2, base - 6, 1, rgb(100, 130, 168))
    # the soaring stepped campanile — lombard tiers, white bands
    tx = x + 8
    c.fill_rect(tx - 2, base - 16, tx + 2, base, brick)
    c.line(tx - 2, base - 16, tx - 2, base, dark)
    # stepped tiers — each narrower
    c.fill_rect(tx - 3, base - 14, tx + 3, base - 13, white)
    c.fill_rect(tx - 3, base - 17, tx + 3, base - 16, white)
    c.fill_rect(tx - 2, base - 19, tx + 2, base - 17, brick)
    c.fill_rect(tx - 2, base - 19, tx + 2, base - 18, white)
    # lancet openings in the belfry
    c.line(tx, base - 14, tx, base - 12, INK)
    # pyramidal cap
    c.fill_poly([(tx - 3, base - 19), (tx, base - 24), (tx + 3, base - 19)], rgb(88, 92, 100))


def draw_enda_mariam(c, x, base):
    """Enda Mariam Orthodox Cathedral: the eritrean orthodox mass —
    layered stone blocks, twin small towers, the great hip roofs."""
    stone = rgb(206, 192, 166)
    dark = rgb(164, 150, 126)
    iron = rgb(148, 110, 74)
    # the layered stone mass — orthodox monumentality
    c.fill_rect(x - 8, base - 7, x + 8, base, stone)
    c.fill_rect(x - 6, base - 10, x + 6, base - 7, stone)
    c.line(x - 8, base - 7, x + 8, base - 7, dark)
    c.line(x - 6, base - 10, x + 6, base - 10, dark)
    # great hip roofs
    c.fill_poly([(x - 6, base - 10), (x, base - 14), (x + 6, base - 10)], iron)
    # twin small towers flanking the entrance
    for tx in (x - 9, x + 8):
        c.fill_rect(tx, base - 9, tx + 1, base, stone)
        c.fill_poly([(tx - 1, base - 9), (tx, base - 11), (tx + 2, base - 9)], iron)
    # entrance
    c.fill_rect(x - 1, base - 3, x + 1, base, rgb(66, 54, 42))


def draw_khulafa_mosque(c, x, base):
    """Al Khulafa Al Rashiudin Mosque: asmara's landmark mosque —
    cream prayer hall, copper dome, paired minarets at the front."""
    cream = rgb(232, 222, 198)
    dark = rgb(186, 176, 152)
    copper = rgb(146, 110, 66)
    c.fill_rect(x - 7, base - 6, x + 7, base, cream)
    paint_dome(c, x, base - 6, 3, copper)
    for mx in (x - 8, x + 7):
        paint_minaret(c, mx, base, 11, cream)
    for wx in range(x - 5, x + 6, 3):
        c.line(wx, base - 2, wx, base - 4, INK)


def draw_fiat_tagliero(c, x, base):
    """Fiat Tagliero: the futurist service station — the giant cantilevered
    concrete 'wings' of an aeroplane, the central tower. An icon of
    modernist asmara — a building shaped like an aircraft."""
    concrete = rgb(224, 216, 200)
    dark = rgb(178, 170, 154)
    glass = rgb(110, 146, 170)
    # the great cantilevered wings — long horizontal planes tapering
    c.fill_poly([(x - 11, base - 10), (x - 2, base - 8), (x - 2, base - 7), (x - 11, base - 9)], concrete)
    c.fill_poly([(x + 2, base - 8), (x + 11, base - 10), (x + 11, base - 9), (x + 2, base - 7)], concrete)
    c.line(x - 11, base - 10, x - 2, base - 8, dark)
    c.line(x + 2, base - 8, x + 11, base - 10, dark)
    # central tower — the office block
    c.fill_rect(x - 2, base - 12, x + 2, base, concrete)
    c.line(x - 2, base - 12, x - 2, base, dark)
    c.fill_rect(x - 1, base - 8, x + 1, base - 5, glass)
    # tower cap
    c.fill_rect(x - 3, base - 13, x + 3, base - 12, concrete)
    c.line(x - 3, base - 13, x + 3, base - 13, dark)


def draw_cinema_impero(c, x, base):
    """Cinema Impero: the art-deco cinema — stepped facade, vertical
    sign tower, horizontal streamline massing."""
    cream = rgb(230, 224, 210)
    dark = rgb(184, 178, 164)
    red = rgb(190, 76, 56)
    # horizontal streamline mass
    c.fill_rect(x - 8, base - 6, x + 6, base, cream)
    c.line(x - 8, base - 6, x + 6, base - 6, dark)
    # rounded marquee band
    c.fill_rect(x - 8, base - 4, x + 6, base - 3, red)
    # stepped vertical sign tower — the deco fin
    c.fill_rect(x + 6, base - 12, x + 9, base, cream)
    c.line(x + 6, base - 12, x + 6, base, dark)
    c.fill_rect(x + 6, base - 14, x + 9, base - 12, cream)
    c.fill_rect(x + 7, base - 15, x + 8, base - 14, red)


LANDMARKS = [
    ("asmara-cathedral", draw_asmara_cathedral, 20),
    ("enda-mariam-orthodox-cathedral", draw_enda_mariam, 56),
    ("al-khulafa-al-rashiudin-mosque", draw_khulafa_mosque, 94),
    ("fiat-tagliero-tower", draw_fiat_tagliero, 130),
    ("cinema-impero-tower", draw_cinema_impero, 162),
]
