"""Bespoke landmark portraits for Majuro — one file per city so parallel
authoring never contends over the monolith.
"""

from generate.landmark_kit import GOLD, INK, rgb


CITY_ID = "majuro"


def draw_assumption_cathedral(c, x, base):
    """Cathedral of the Assumption, Majuro: the white island cathedral —
    broad gabled nave, central rose, slim corner tower with cross."""
    white = rgb(238, 236, 228)
    dark = rgb(192, 190, 182)
    slate = rgb(100, 104, 112)
    c.fill_rect(x - 9, base - 7, x + 4, base, white)
    c.fill_poly([(x - 9, base - 7), (x - 2, base - 13), (x + 4, base - 7)], slate)
    c.line(x - 9, base - 7, x - 2, base - 13, dark)
    c.fill_circle(x - 2, base - 5, 1, rgb(100, 130, 168))
    for wx in range(x - 7, x + 3, 3):
        c.line(wx, base - 2, wx, base - 4, INK)
    # slim corner tower
    c.fill_rect(x + 7, base - 12, x + 9, base, white)
    c.fill_rect(x + 8, base - 10, x + 8, base - 8, INK)
    c.fill_poly([(x + 6, base - 12), (x + 8, base - 17), (x + 10, base - 12)], slate)
    c.line(x + 8, base - 17, x + 8, base - 19, GOLD)


def draw_marshalls_capitol(c, x, base):
    """Marshall Islands Capitol: the white modern complex — long low
    horizontal block, wide curved canopy arc over the central entry."""
    white = rgb(232, 230, 224)
    dark = rgb(186, 184, 178)
    glass = rgb(120, 156, 178)
    width = 24
    x0 = x - width // 2
    # long low block
    c.fill_rect(x0, base - 6, x0 + width, base, white)
    c.fill_rect(x0 + 1, base - 4, x0 + width - 1, base - 3, glass)
    # roof line
    c.fill_rect(x0 - 1, base - 7, x0 + width + 1, base - 6, white)
    c.line(x0 - 1, base - 7, x0 + width + 1, base - 7, dark)
    # the curved entry canopy — shallow arc over the center
    c.fill_ellipse(x, base - 8, 4, 2, white)
    c.line(x - 4, base - 7, x + 4, base - 7, dark)


def draw_marshalls_stadium(c, x, base):
    """Marshall Islands National Stadium: the modest island ground —
    grass terraces, small central grandstand with simple roof."""
    concrete = rgb(204, 202, 196)
    dark = rgb(164, 162, 156)
    width = 26
    x0 = x - width // 2
    c.fill_rect(x0, base - 2, x0 + width, base, rgb(110, 148, 98))
    c.fill_rect(x - 5, base - 4, x + 5, base - 2, concrete)
    c.fill_rect(x - 6, base - 6, x + 6, base - 5, concrete)
    c.line(x - 6, base - 6, x + 6, base - 6, dark)


def draw_alele_museum(c, x, base):
    """Alele Museum: the compact archive — small single-storey block,
    louvers, shallow hip roof in the island manner."""
    cream = rgb(222, 214, 196)
    dark = rgb(180, 172, 154)
    iron = rgb(144, 124, 96)
    width = 16
    x0 = x - width // 2
    c.fill_rect(x0, base - 5, x0 + width, base, cream)
    for wx in range(x0 + 2, x0 + width - 1, 4):
        c.fill_rect(wx, base - 3, wx + 1, base - 1, rgb(100, 128, 148))
    # shallow hip roof
    c.fill_poly([(x0 - 1, base - 5), (x0 + 2, base - 8), (x0 + width - 2, base - 8), (x0 + width + 1, base - 5)], iron)
    c.line(x0 - 1, base - 5, x0 + 2, base - 8, dark)


def draw_peace_park_memorial(c, x, base):
    """Majuro Peace Park Memorial: the remembrance monument — white
    cenotaph slab on a stepped base, flanking flag poles."""
    white = rgb(234, 232, 226)
    dark = rgb(188, 186, 180)
    # stepped base
    c.fill_rect(x - 4, base - 1, x + 4, base, white)
    c.fill_rect(x - 3, base - 3, x + 3, base - 1, white)
    # cenotaph slab — upright rectangular monolith
    c.fill_rect(x - 2, base - 11, x + 2, base - 3, white)
    c.line(x - 2, base - 11, x - 2, base - 3, dark)
    c.line(x + 2, base - 11, x + 2, base - 3, dark)
    c.fill_rect(x - 2, base - 11, x + 2, base - 10, dark)
    # flanking flag poles
    for fx in (x - 6, x + 6):
        c.line(fx, base - 12, fx, base, dark)
        c.fill_rect(fx, base - 12, fx + 2, base - 11, rgb(100, 110, 150))


LANDMARKS = [
    ("cathedral-of-the-assumption-majuro", draw_assumption_cathedral, 20),
    ("marshall-islands-capitol", draw_marshalls_capitol, 56),
    ("marshall-islands-national-stadium", draw_marshalls_stadium, 94),
    ("alele-museum", draw_alele_museum, 130),
    ("majuro-peace-park-memorial", draw_peace_park_memorial, 162),
]
