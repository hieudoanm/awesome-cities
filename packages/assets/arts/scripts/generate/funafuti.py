"""Bespoke landmark portraits for Funafuti — one file per city so parallel
authoring never contends over the monolith.
"""

from generate.landmark_kit import GOLD, INK, rgb


CITY_ID = "funafuti"


def draw_teone_church(c, x, base):
    """Teone Church: the large white island church — long gabled nave,
    lancet rows, small bell gable over the entry."""
    white = rgb(238, 236, 228)
    dark = rgb(192, 190, 182)
    roof = rgb(160, 88, 66)
    # long nave
    c.fill_rect(x - 10, base - 7, x + 8, base, white)
    c.fill_poly([(x - 10, base - 7), (x - 1, base - 12), (x + 8, base - 7)], roof)
    c.line(x - 10, base - 7, x - 1, base - 12, dark)
    # lancet rows
    for wx in range(x - 8, x + 7, 3):
        c.line(wx, base - 2, wx, base - 5, INK)
    # bell gable — the small entry-front wall belfry
    c.fill_rect(x - 11, base - 10, x - 8, base, white)
    c.fill_rect(x - 10, base - 8, x - 9, base - 6, INK)
    c.fill_poly([(x - 11, base - 10), (x - 9, base - 14), (x - 8, base - 10)], roof)
    c.line(x - 9, base - 14, x - 9, base - 16, GOLD)


def draw_funafuti_stadium(c, x, base):
    """Funafuti Stadium: the island's one ground — simple grass ring,
    tiny covered grandstand, palm-fringed."""
    concrete = rgb(204, 202, 196)
    dark = rgb(164, 162, 156)
    width = 26
    x0 = x - width // 2
    c.fill_rect(x0, base - 2, x0 + width, base, rgb(110, 148, 98))
    c.fill_rect(x - 4, base - 4, x + 4, base - 2, concrete)
    c.fill_rect(x - 5, base - 6, x + 5, base - 5, concrete)
    c.line(x - 5, base - 6, x + 5, base - 6, dark)
    # palm hints at the flanks
    for px in (x0 + 1, x0 + width - 2):
        c.line(px, base - 2, px, base - 6, rgb(120, 96, 64))
        c.line(px, base - 6, px - 2, base - 7, rgb(70, 120, 66))
        c.line(px, base - 6, px + 2, base - 7, rgb(70, 120, 66))
        c.line(px, base - 6, px, base - 8, rgb(70, 120, 66))


def draw_tuvalu_parliament(c, x, base):
    """Tuvalu Parliament House: the small modern chamber — white block,
    deep entry porch, wide low-pitched roof."""
    white = rgb(232, 230, 224)
    dark = rgb(186, 184, 178)
    iron = rgb(148, 130, 100)
    width = 16
    x0 = x - width // 2
    c.fill_rect(x0, base - 6, x0 + width, base, white)
    # wide low-pitched roof
    c.fill_poly([(x0 - 1, base - 6), (x, base - 10), (x0 + width + 1, base - 6)], iron)
    c.line(x0 - 1, base - 6, x, base - 10, dark)
    # entry porch — projecting gabled bay
    c.fill_rect(x - 2, base - 4, x + 2, base, white)
    c.fill_poly([(x - 2, base - 4), (x, base - 7), (x + 2, base - 4)], iron)
    c.fill_rect(x - 1, base - 2, x + 1, base, rgb(70, 64, 56))


def draw_falekaupule(c, x, base):
    """Funafuti Falekaupule: the traditional meeting hall — the great
    thatch roof sweeping low over open sides, pandanus texture."""
    thatch = rgb(158, 128, 88)
    dark = rgb(124, 98, 66)
    post = rgb(142, 120, 92)
    width = 22
    x0 = x - width // 2
    # open posts — the hall is wall-less
    for px in range(x0 + 2, x0 + width - 1, 4):
        c.line(px, base - 4, px, base, post)
    # great sweeping thatch — deeper than tall
    c.fill_poly([(x0 - 1, base - 4), (x, base - 12), (x0 + width + 1, base - 4)], thatch)
    # pandanus lash lines
    for t in range(3):
        ly = base - 5 - t * 2
        half = width // 2 - t * 2 - 1
        c.line(x - half, ly, x + half, ly, dark)
    # finial at the peak
    c.set(x, base - 13, dark)


def draw_funafuti_town_hall(c, x, base):
    """Funafuti Town Hall: the compact civic block — white two-storey,
    louvered upper level, entry stairs."""
    white = rgb(232, 230, 224)
    dark = rgb(186, 184, 178)
    iron = rgb(148, 130, 100)
    width = 14
    x0 = x - width // 2
    c.fill_rect(x0, base - 8, x0 + width, base, white)
    # louvered upper level
    for ly in range(base - 5, base - 8, -1):
        c.line(x0 + 1, ly, x0 + width - 1, ly, dark)
    # ground openings
    for wx in range(x0 + 2, x0 + width - 1, 4):
        c.fill_rect(wx, base - 2, wx + 1, base, rgb(70, 64, 56))
    # gabled roof
    c.fill_poly([(x0 - 1, base - 8), (x, base - 11), (x0 + width + 1, base - 8)], iron)
    c.line(x0 - 1, base - 8, x, base - 11, dark)


LANDMARKS = [
    ("teone-church", draw_teone_church, 20),
    ("funafuti-stadium", draw_funafuti_stadium, 56),
    ("tuvalu-parliament-house", draw_tuvalu_parliament, 94),
    ("funafuti-falekaupule", draw_falekaupule, 130),
    ("funafuti-town-hall", draw_funafuti_town_hall, 162),
]
