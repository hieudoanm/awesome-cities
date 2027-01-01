"""Bespoke landmark portraits for Mbabane — one file per city so parallel
authoring never contends over the monolith.
"""

from generate.landmark_kit import GOLD, INK, paint_dome, rgb


CITY_ID = "mbabane"


def draw_assumption_mbabane(c, x, base):
    """Our Lady of the Assumption Cathedral, Mbabane: the catholic
    cathedral — red-brick gabled nave, small twin towers."""
    brick = rgb(164, 96, 64)
    dark = rgb(128, 72, 48)
    slate = rgb(96, 100, 108)
    for tx in (x - 8, x + 4):
        c.fill_rect(tx, base - 10, tx + 3, base, brick)
        c.line(tx, base - 10, tx, base, dark)
        c.fill_rect(tx + 1, base - 7, tx + 2, base - 5, INK)
        c.fill_poly([(tx - 1, base - 10), (tx + 1, base - 13), (tx + 4, base - 10)], slate)
    c.fill_rect(x - 5, base - 8, x + 4, base, brick)
    c.fill_poly([(x - 5, base - 8), (x, base - 11), (x + 4, base - 8)], slate)
    c.fill_rect(x - 1, base - 2, x + 1, base, rgb(64, 48, 34))


def draw_mbabane_mosque(c, x, base):
    """Mbabane Mosque: the green-domed mosque — white prayer hall,
    pencil minaret."""
    white = rgb(240, 238, 232)
    dark = rgb(194, 192, 186)
    green = rgb(74, 130, 86)
    c.fill_rect(x - 7, base - 5, x + 7, base, white)
    c.line(x - 7, base - 5, x + 7, base - 5, dark)
    paint_dome(c, x, base - 5, 3, green)
    for wx in range(x - 5, x + 6, 3):
        c.fill_rect(wx, base - 3, wx, base - 1, INK)
    tx = x + 9
    c.fill_rect(tx, base - 11, tx + 1, base, white)
    c.fill_rect(tx - 1, base - 8, tx + 2, base - 7, dark)
    c.fill_poly([(tx - 1, base - 11), (tx, base - 14), (tx + 2, base - 11)], green)


def draw_somhlolo(c, x, base):
    """Somhlolo National Stadium: the national bowl — continuous ring,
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


def draw_sobhuza_memorial(c, x, base):
    """King Sobhuza II Memorial: the royal memorial park — the bronze
    king statue on the tall plinth, guarded ceremonial court."""
    bronze = rgb(112, 96, 64)
    stone = rgb(206, 198, 180)
    dark = rgb(164, 156, 140)
    # tall plinth
    c.fill_rect(x - 2, base - 6, x + 2, base, stone)
    c.line(x - 2, base - 6, x - 2, base, dark)
    c.fill_rect(x - 3, base - 2, x + 3, base - 1, dark)
    c.fill_rect(x - 2, base - 7, x + 2, base - 6, stone)
    # the king — robed figure, staff in hand
    c.fill_rect(x - 1, base - 11, x + 1, base - 7, bronze)
    c.set(x, base - 12, bronze)
    c.line(x + 1, base - 9, x + 2, base - 11, bronze)
    c.line(x + 2, base - 11, x + 2, base - 6, dark)
    # flanking shield posts — the ceremonial guard court
    for px in (x - 5, x + 5):
        c.fill_rect(px, base - 4, px + 1, base, stone)
        c.fill_ellipse(px, base - 5, 1, 1, dark)


def draw_eswatini_parliament(c, x, base):
    """Parliament of Eswatini: the lobamba assembly — the great
    beehive-inspired chamber, thatch-toned dome roof."""
    cream = rgb(228, 220, 204)
    dark = rgb(182, 174, 158)
    thatch = rgb(150, 118, 78)
    # circular chamber — the drum
    c.fill_rect(x - 7, base - 4, x + 7, base, cream)
    c.line(x - 7, base - 4, x + 7, base - 4, dark)
    # the domed thatch-toned roof — echoing the royal beehive huts
    c.fill_ellipse(x, base - 4, 7, 4, thatch)
    c.line(x - 5, base - 6, x + 5, base - 6, rgb(116, 88, 56))
    c.line(x, base - 8, x, base - 10, GOLD)
    # entry
    c.fill_rect(x - 1, base - 2, x + 1, base, INK)


LANDMARKS = [
    ("our-lady-of-the-assumption-cathedral-mbabane", draw_assumption_mbabane, 20),
    ("mbabane-mosque", draw_mbabane_mosque, 56),
    ("somhlolo-national-stadium", draw_somhlolo, 94),
    ("king-sobhuza-ii-memorial", draw_sobhuza_memorial, 130),
    ("parliament-of-eswatini", draw_eswatini_parliament, 162),
]
