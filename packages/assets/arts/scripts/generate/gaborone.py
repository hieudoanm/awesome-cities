"""Bespoke landmark portraits for Gaborone — one file per city so
parallel authoring never contends over the monolith.
"""

from generate.landmark_kit import GOLD, INK, rgb


CITY_ID = "gaborone"


def draw_three_dikgosi(c, x, base):
    """Three Dikgosi Monument: the bronze chiefs — three tall figures of
    the founding chiefs standing in a row on the plinth terrace."""
    bronze = rgb(112, 96, 64)
    stone = rgb(206, 198, 180)
    dark = rgb(164, 156, 140)
    # plinth terrace
    c.fill_rect(x - 9, base - 2, x + 9, base, stone)
    c.line(x - 9, base - 2, x + 9, base - 2, dark)
    # the three chiefs — tall bronze figures in a row
    for fx in (x - 5, x, x + 5):
        # body
        c.fill_rect(fx - 1, base - 9, fx + 1, base - 2, bronze)
        # head
        c.set(fx, base - 10, bronze)
        # one arm gesturing — each slightly different pose
        if fx < x:
            c.line(fx + 1, base - 7, fx + 2, base - 5, bronze)
        elif fx == x:
            c.line(fx - 1, base - 8, fx - 2, base - 10, bronze)
        else:
            c.line(fx + 1, base - 8, fx + 2, base - 10, bronze)


def draw_christ_king_gaborone(c, x, base):
    """Christ the King Cathedral, Gaborone: the catholic cathedral —
    modern gabled nave, detached bell tower."""
    cream = rgb(228, 220, 204)
    dark = rgb(182, 174, 158)
    slate = rgb(98, 102, 110)
    c.fill_rect(x - 8, base - 8, x + 6, base, cream)
    c.fill_poly([(x - 8, base - 8), (x - 1, base - 13), (x + 6, base - 8)], slate)
    for wx in range(x - 6, x + 5, 3):
        c.line(wx, base - 2, wx, base - 5, INK)
    tx = x + 9
    c.fill_rect(tx - 1, base - 12, tx + 1, base, cream)
    c.fill_rect(tx - 1, base - 10, tx + 1, base - 8, INK)
    c.fill_poly([(tx - 2, base - 12), (tx, base - 15), (tx + 2, base - 12)], slate)
    c.line(tx, base - 15, tx, base - 17, GOLD)


def draw_botswana_museum(c, x, base):
    """National Museum of Botswana: the cultural hall — long low mass,
    hipped roof, deep veranda."""
    cream = rgb(228, 218, 198)
    dark = rgb(184, 174, 154)
    iron = rgb(148, 128, 100)
    width = 18
    x0 = x - width // 2
    c.fill_rect(x0, base - 6, x0 + width, base, cream)
    for px in range(x0 + 1, x0 + width, 3):
        c.line(px, base - 4, px, base, dark)
    for wx in range(x0 + 2, x0 + width - 1, 4):
        c.fill_rect(wx, base - 4, wx + 1, base - 2, rgb(100, 128, 148))
    c.fill_poly([(x0 - 1, base - 6), (x0 + 3, base - 9), (x0 + width - 3, base - 9), (x0 + width + 1, base - 6)], iron)


def draw_botswana_stadium(c, x, base):
    """Botswana National Stadium: the national bowl — continuous ring,
    white cantilevered roof ring."""
    white = rgb(228, 230, 232)
    dark = rgb(182, 186, 192)
    width = 26
    x0 = x - width // 2
    c.fill_rect(x0 + 2, base - 5, x0 + width - 2, base, rgb(96, 102, 112))
    c.fill_rect(x0 + 3, base - 4, x0 + width - 3, base, white)
    c.line(x0 + 3, base - 2, x0 + width - 3, base - 2, dark)
    c.fill_ellipse(x, base - 8, width // 2 - 1, 2, white)
    c.line(x0 + 2, base - 8, x0 + width - 2, base - 8, dark)


def draw_botswana_parliament(c, x, base):
    """Parliament of Botswana: the national assembly — white mass,
    columned entry, flag."""
    white = rgb(234, 232, 226)
    dark = rgb(188, 186, 180)
    width = 18
    x0 = x - width // 2
    c.fill_rect(x0, base - 7, x0 + width, base, white)
    for px in range(x0 + 2, x0 + width - 1, 3):
        c.line(px, base - 5, px, base, dark)
    c.fill_rect(x0 + 1, base - 6, x0 + width - 1, base - 5, white)
    c.fill_rect(x0 - 1, base - 8, x0 + width + 1, base - 7, white)
    c.fill_rect(x - 1, base - 4, x + 1, base, INK)
    c.line(x, base - 8, x, base - 12, rgb(110, 110, 110))
    c.fill_rect(x, base - 12, x + 2, base - 11, rgb(88, 136, 190))


LANDMARKS = [
    ("three-dikgosi-monument", draw_three_dikgosi, 20),
    ("christ-the-king-cathedral-gaborone", draw_christ_king_gaborone, 56),
    ("national-museum-botswana", draw_botswana_museum, 94),
    ("botswana-national-stadium", draw_botswana_stadium, 130),
    ("parliament-of-botswana", draw_botswana_parliament, 162),
]
