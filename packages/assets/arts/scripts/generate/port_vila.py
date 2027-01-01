"""Bespoke landmark portraits for Port Vila — one file per city so parallel
authoring never contends over the monolith.
"""

from generate.landmark_kit import GOLD, INK, rgb


CITY_ID = "port-vila"


def draw_vanuatu_museum(c, x, base):
    """National Museum of Vanuatu: the modest museum block — long low
    gabled hall with a carved barge-board gable, tropical shutters."""
    cream = rgb(222, 210, 184)
    dark = rgb(180, 168, 144)
    iron = rgb(140, 120, 92)
    width = 18
    x0 = x - width // 2
    c.fill_rect(x0, base - 6, x0 + width, base, cream)
    for wx in range(x0 + 2, x0 + width - 1, 4):
        c.fill_rect(wx, base - 4, wx + 1, base - 2, rgb(100, 128, 148))
    # deep gabled roof with decorated barge boards
    c.fill_poly([(x0 - 1, base - 6), (x0 + width // 2, base - 11), (x0 + width + 1, base - 6)], iron)
    c.line(x0 - 1, base - 6, x0 + width // 2, base - 11, rgb(108, 90, 66))
    c.line(x0 + width + 1, base - 6, x0 + width // 2, base - 11, rgb(108, 90, 66))


def draw_sacred_heart_vila(c, x, base):
    """Sacred Heart Cathedral, Port Vila: the white modern cathedral —
    clean gabled nave, slim detached bell tower with open arches."""
    white = rgb(238, 236, 228)
    dark = rgb(192, 190, 182)
    slate = rgb(100, 104, 112)
    # gabled nave
    c.fill_rect(x - 8, base - 7, x + 3, base, white)
    c.fill_poly([(x - 8, base - 7), (x - 2, base - 13), (x + 3, base - 7)], slate)
    c.line(x - 8, base - 7, x - 2, base - 13, dark)
    # slit windows
    for wx in range(x - 6, x + 2, 3):
        c.line(wx, base - 2, wx, base - 5, INK)
    # slim detached bell tower
    c.fill_rect(x + 6, base - 14, x + 9, base, white)
    c.fill_rect(x + 7, base - 12, x + 8, base - 9, INK)
    c.fill_poly([(x + 5, base - 14), (x + 7, base - 19), (x + 10, base - 14)], slate)
    c.line(x + 7, base - 19, x + 7, base - 21, GOLD)


def draw_port_vila_market(c, x, base):
    """Port Vila Central Market: the waterfront market house — one long
    open-sided hall, bright coral-red roof over the trading bays."""
    coral = rgb(196, 96, 72)
    dark = rgb(154, 74, 56)
    post = rgb(150, 130, 104)
    width = 26
    x0 = x - width // 2
    # open bays — posts with dark gaps between
    for px in range(x0, x0 + width + 1, 4):
        c.fill_rect(px, base - 5, px, base, post)
    c.fill_rect(x0 + 1, base - 2, x0 + width - 1, base - 1, rgb(70, 60, 50))
    # big coral gabled roof
    c.fill_poly([(x0 - 1, base - 5), (x0 + width // 2, base - 10), (x0 + width + 1, base - 5)], coral)
    c.line(x0 - 1, base - 5, x0 + width // 2, base - 10, dark)
    c.line(x0 + width + 1, base - 5, x0 + width // 2, base - 10, dark)


def draw_korman_stadium(c, x, base):
    """Korman Stadium: the modern arena — continuous grandstand ring with
    sweeping white cantilever roofs over the straight sides."""
    white = rgb(228, 230, 232)
    dark = rgb(182, 186, 192)
    width = 28
    x0 = x - width // 2
    c.fill_rect(x0 + 2, base - 6, x0 + width - 2, base, white)
    c.fill_rect(x0 + 4, base - 8, x0 + width - 4, base - 6, rgb(92, 98, 108))
    c.line(x0 + 2, base - 2, x0 + width - 2, base - 2, dark)
    # sweeping roof canopies
    c.fill_rect(x0, base - 10, x0 + width // 2 - 1, base - 9, white)
    c.fill_rect(x0 + width // 2 + 1, base - 10, x0 + width, base - 9, white)
    c.line(x0, base - 10, x0 + width // 2 - 1, base - 10, dark)
    c.line(x0 + width // 2 + 1, base - 10, x0 + width, base - 10, dark)


def draw_vanuatu_parliament(c, x, base):
    """Parliament House of Vanuatu: the white colonial-modern government
    block — shallow gabled wings flanking the central chamber with its
    wide low-pitched roof."""
    white = rgb(234, 232, 224)
    dark = rgb(188, 186, 178)
    iron = rgb(148, 130, 100)
    width = 20
    x0 = x - width // 2
    # central chamber — wide low roof
    c.fill_rect(x0 + 4, base - 8, x0 + width - 4, base, white)
    c.fill_poly([(x0 + 3, base - 8), (x, base - 12), (x0 + width - 3, base - 8)], iron)
    c.line(x0 + 3, base - 8, x, base - 12, dark)
    # flanking gabled wings
    for wx0 in (x0, x0 + width - 4):
        c.fill_rect(wx0, base - 5, wx0 + 4, base, white)
        c.fill_poly([(wx0 - 1, base - 5), (wx0 + 2, base - 8), (wx0 + 5, base - 5)], iron)
    # flag pole
    c.line(x, base - 12, x, base - 16, INK)


LANDMARKS = [
    ("national-museum-of-vanuatu", draw_vanuatu_museum, 20),
    ("sacred-heart-cathedral-port-vila", draw_sacred_heart_vila, 56),
    ("port-vila-central-market", draw_port_vila_market, 94),
    ("korman-stadium", draw_korman_stadium, 130),
    ("parliament-house-of-vanuatu", draw_vanuatu_parliament, 162),
]
