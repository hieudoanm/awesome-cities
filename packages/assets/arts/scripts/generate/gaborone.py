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
    """Christ the King Cathedral: post-independence tropical modernism —
    a steep gabled nave beside the tall open cross belfry."""
    cream = rgb(230, 222, 202)
    shadow = rgb(174, 164, 144)
    roof = rgb(86, 96, 104)
    # steep modern nave, almost an A-frame
    c.fill_poly([(x - 8, base), (x - 1, base - 13), (x + 6, base)], cream)
    c.fill_poly([(x - 8, base), (x - 1, base - 13), (x + 6, base), (x + 5, base - 1), (x - 1, base - 11), (x - 7, base - 1)], roof)
    c.fill_rect(x - 2, base - 3, x + 1, base, INK)
    # detached open belfry — two posts and the high cross
    tx = x + 9
    c.line(tx - 1, base, tx - 1, base - 13, cream)
    c.line(tx + 1, base, tx + 1, base - 13, cream)
    c.line(tx - 2, base - 10, tx + 2, base - 10, shadow)
    c.line(tx, base - 13, tx, base - 17, GOLD)
    c.line(tx - 1, base - 15, tx + 1, base - 15, GOLD)


def draw_botswana_museum(c, x, base):
    """National Museum of Botswana: the low beige museum wing and the
    traditional thatched rondavel in its cultural village."""
    beige = rgb(216, 198, 164)
    dark = rgb(166, 148, 118)
    thatch = rgb(132, 96, 52)
    # long single-storey gallery with covered walkway
    c.fill_rect(x - 10, base - 5, x + 4, base, beige)
    c.line(x - 10, base - 5, x + 4, base - 5, dark)
    c.fill_rect(x - 11, base - 6, x + 5, base - 5, rgb(226, 210, 178))
    for px in range(x - 8, x + 4, 3):
        c.line(px, base - 4, px, base, dark)
    # round rondavel with conical thatch at the right
    rx = x + 8
    c.fill_rect(rx - 3, base - 4, rx + 3, base, rgb(190, 148, 96))
    c.fill_poly([(rx - 5, base - 4), (rx, base - 10), (rx + 5, base - 4)], thatch)
    c.line(rx, base - 10, rx, base - 11, dark)
    c.fill_rect(rx - 1, base - 2, rx, base, INK)


def draw_botswana_stadium(c, x, base):
    """Botswana National Stadium: a low open bowl with blue seating and
    the neat white canopy over the main grandstand."""
    concrete = rgb(196, 194, 186)
    dark = rgb(146, 144, 136)
    blue = rgb(55, 104, 178)
    width = 25
    x0 = x - width // 2
    c.fill_rect(x0 + 2, base - 5, x0 + width - 2, base, concrete)
    c.fill_rect(x0 + 4, base - 4, x0 + width - 4, base - 2, blue)
    c.line(x0 + 2, base - 2, x0 + width - 2, base - 2, dark)
    c.fill_rect(x - 6, base - 8, x + 6, base - 7, rgb(230, 228, 220))
    c.fill_poly([(x - 6, base - 8), (x, base - 10), (x + 6, base - 8)], rgb(230, 228, 220))
    c.line(x - 6, base - 8, x + 6, base - 8, dark)
    for fx in (x0, x0 + width):
        c.line(fx, base, fx, base - 10, dark)
        c.set(fx, base - 11, GOLD)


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
