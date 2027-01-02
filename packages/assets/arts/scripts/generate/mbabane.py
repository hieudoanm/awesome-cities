"""Bespoke landmark portraits for Mbabane — one file per city so parallel
authoring never contends over the monolith.
"""

from generate.landmark_kit import GOLD, INK, paint_dome, rgb


CITY_ID = "mbabane"


def draw_assumption_mbabane(c, x, base):
    """Our Lady of the Assumption Cathedral Mbabane: modest modern cathedral —
    pale plastered nave, sharp red roof and offset square bell tower."""
    white = rgb(238, 236, 218)
    roof = rgb(150, 72, 44)
    dark = rgb(70, 64, 56)
    c.fill_rect(x - 9, base - 9, x + 9, base, white)
    c.fill_poly([(x - 11, base - 9), (x, base - 16), (x + 11, base - 9)], roof)
    # offset tower rather than a centered Gothic spire
    c.fill_rect(x + 6, base - 20, x + 10, base, white)
    c.fill_rect(x + 7, base - 16, x + 9, base - 12, INK)
    c.fill_poly([(x + 5, base - 20), (x + 8, base - 26), (x + 11, base - 20)], roof)
    c.line(x + 8, base - 26, x + 8, base - 30, dark)
    c.line(x + 6, base - 28, x + 10, base - 28, dark)
    c.fill_circle(x, base - 6, 2, INK)
    c.fill_rect(x - 2, base - 6, x + 2, base, INK)

def draw_mbabane_mosque(c, x, base):
    """Mbabane Mosque: small urban mosque — white arched hall, blue dome and
    a slim single minaret against Eswatini's green valley slopes."""
    white = rgb(238, 236, 218)
    blue = rgb(70, 110, 160)
    hills = rgb(64, 108, 62)
    c.fill_poly([(x - 15, base - 4), (x - 9, base - 10), (x - 2, base - 6), (x + 7, base - 11), (x + 15, base - 4)], hills)
    c.fill_rect(x - 10, base - 8, x + 10, base, white)
    for cx in (x - 5, x, x + 5):
        c.fill_circle(cx, base - 5, 1, INK)
        c.fill_rect(cx - 1, base - 5, cx + 1, base, INK)
    c.fill_circle(x, base - 11, 4, blue)
    c.fill_rect(x - 4, base - 11, x + 4, base - 8, blue)
    c.line(x, base - 15, x, base - 18, GOLD)
    c.fill_rect(x + 11, base - 22, x + 13, base, white)
    c.fill_circle(x + 12, base - 23, 2, blue)
    c.line(x + 12, base - 25, x + 12, base - 28, GOLD)

def draw_somhlolo(c, x, base):
    """Somhlolo National Stadium: Eswatini's valley stadium — red seating ring,
    green field and close forested hills."""
    concrete = rgb(170, 166, 148)
    red = rgb(170, 62, 48)
    green = rgb(58, 132, 72)
    hills = rgb(64, 108, 62)
    c.fill_poly([(x - 16, base - 5), (x - 9, base - 12), (x - 2, base - 7), (x + 7, base - 13), (x + 16, base - 5)], hills)
    c.fill_ellipse(x, base - 4, 14, 5, concrete)
    c.fill_ellipse(x, base - 4, 11, 4, red)
    c.fill_ellipse(x, base - 4, 8, 3, green)
    c.fill_rect(x - 8, base - 4, x + 8, base - 2, green)
    c.fill_rect(x - 6, base - 10, x + 6, base - 8, rgb(232, 232, 220))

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
