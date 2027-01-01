"""Bespoke landmark portraits for Yaren — one file per city so parallel
authoring never contends over the monolith.
"""

from generate.landmark_kit import GOLD, INK, rgb


CITY_ID = "yaren"


def draw_nauru_parliament(c, x, base):
    """Parliament House of Nauru: the modern white chamber — low circular
    drum of the assembly hall, broad flat roof disc, flag mast."""
    white = rgb(234, 232, 226)
    dark = rgb(188, 186, 180)
    glass = rgb(120, 156, 178)
    # circular drum of the chamber
    c.fill_ellipse(x, base - 3, 11, 3, white)
    c.fill_rect(x - 11, base - 3, x + 11, base, white)
    # ribbon glazing ring
    c.line(x - 9, base - 2, x + 9, base - 2, glass)
    # broad flat roof disc overhanging
    c.fill_ellipse(x, base - 6, 12, 2, white)
    c.line(x - 11, base - 5, x + 11, base - 5, dark)
    # flag mast
    c.line(x, base - 8, x, base - 14, dark)
    c.fill_rect(x, base - 14, x + 3, base - 13, rgb(60, 70, 140))


def draw_denigomodu_church(c, x, base):
    """Denigomodu Church: the white island church — gabled nave, slim
    front tower capped by a cross, shuttered openings."""
    white = rgb(238, 236, 228)
    dark = rgb(192, 190, 182)
    iron = rgb(150, 128, 98)
    c.fill_rect(x - 8, base - 6, x + 4, base, white)
    c.fill_poly([(x - 8, base - 6), (x - 2, base - 11), (x + 4, base - 6)], iron)
    c.line(x - 8, base - 6, x - 2, base - 11, dark)
    for wx in range(x - 6, x + 3, 3):
        c.fill_rect(wx, base - 4, wx + 1, base - 2, rgb(100, 128, 148))
    # slim front tower
    c.fill_rect(x + 7, base - 10, x + 9, base, white)
    c.fill_poly([(x + 6, base - 10), (x + 8, base - 13), (x + 10, base - 10)], iron)
    c.line(x + 8, base - 13, x + 8, base - 16, GOLD)
    c.line(x + 7, base - 15, x + 9, base - 15, GOLD)


def draw_nauru_stadium(c, x, base):
    """Nauru National Stadium: the island oval — grass ring around the
    aussie-rules pitch, small concrete grandstand."""
    concrete = rgb(204, 202, 196)
    dark = rgb(164, 162, 156)
    width = 26
    x0 = x - width // 2
    # oval grass ring — wider than tall
    c.fill_ellipse(x, base - 2, width // 2, 3, rgb(110, 148, 98))
    # small grandstand
    c.fill_rect(x - 5, base - 5, x + 5, base - 2, concrete)
    c.fill_rect(x - 6, base - 7, x + 6, base - 6, concrete)
    c.line(x - 6, base - 7, x + 6, base - 7, dark)


def draw_christ_the_king(c, x, base):
    """Christ the King Cathedral, Yaren: the coral-white cathedral —
    broad gabled nave, central rose over the entry, small spire."""
    white = rgb(236, 232, 222)
    dark = rgb(190, 186, 176)
    iron = rgb(150, 128, 98)
    c.fill_rect(x - 9, base - 7, x + 9, base, white)
    c.fill_poly([(x - 9, base - 7), (x, base - 13), (x + 9, base - 7)], iron)
    c.line(x - 9, base - 7, x, base - 13, dark)
    c.line(x, base - 13, x + 9, base - 7, dark)
    # rose over the entry
    c.fill_circle(x, base - 5, 1, rgb(100, 130, 168))
    c.fill_rect(x - 1, base - 2, x + 1, base, rgb(70, 64, 56))
    # small spire at the crossing
    c.fill_poly([(x - 2, base - 13), (x, base - 18), (x + 2, base - 13)], iron)
    c.line(x, base - 18, x, base - 20, GOLD)


def draw_nauru_civic_centre(c, x, base):
    """Nauru Civic Centre: the compact modern block — white concrete,
    horizontal sunshade fins, flat roof."""
    white = rgb(232, 230, 224)
    dark = rgb(186, 184, 178)
    glass = rgb(120, 156, 178)
    width = 18
    x0 = x - width // 2
    c.fill_rect(x0, base - 7, x0 + width, base, white)
    # horizontal sunshade fins
    for ly in (base - 3, base - 5):
        c.fill_rect(x0 - 1, ly - 1, x0 + width + 1, ly, white)
        c.line(x0 - 1, ly - 1, x0 + width + 1, ly - 1, dark)
    c.fill_rect(x0 + 1, base - 2, x0 + width - 1, base - 1, glass)
    # flat roof
    c.fill_rect(x0 - 1, base - 8, x0 + width + 1, base - 7, white)
    c.line(x0 - 1, base - 8, x0 + width + 1, base - 8, dark)


LANDMARKS = [
    ("parliament-house-of-nauru", draw_nauru_parliament, 20),
    ("denigomodu-church", draw_denigomodu_church, 56),
    ("nauru-national-stadium", draw_nauru_stadium, 94),
    ("christ-the-king-cathedral", draw_christ_the_king, 130),
    ("nauru-civic-centre", draw_nauru_civic_centre, 162),
]
