"""Bespoke landmark portraits for Kampala — one file per city so parallel
authoring never contends over the monolith.
"""

from generate.landmark_kit import GOLD, INK, paint_dome, rgb


CITY_ID = "kampala"


def draw_uganda_national_mosque(c, x, base):
    """Uganda National Mosque — Gaddafi Mosque: the colossal copper
    dome on old kampala hill, twin towering minarets, marble columns."""
    white = rgb(238, 236, 230)
    dark = rgb(192, 190, 184)
    copper = rgb(150, 108, 64)
    # columned prayer hall
    c.fill_rect(x - 8, base - 6, x + 8, base, white)
    for cx in range(x - 6, x + 7, 3):
        c.line(cx, base - 4, cx, base, dark)
    # the colossal copper dome — the city's largest
    c.fill_ellipse(x, base - 6, 5, 3, copper)
    c.line(x - 3, base - 8, x + 3, base - 8, rgb(116, 82, 48))
    c.line(x, base - 9, x, base - 12, GOLD)
    # twin towering minarets
    for tx in (x - 10, x + 9):
        c.fill_rect(tx, base - 15, tx + 1, base, white)
        c.fill_rect(tx - 1, base - 11, tx + 2, base - 10, dark)
        c.fill_poly([(tx - 1, base - 15), (tx, base - 18), (tx + 2, base - 15)], rgb(100, 104, 112))
        c.line(tx, base - 18, tx, base - 20, GOLD)


def draw_namirembe(c, x, base):
    """Namirembe Cathedral — St Paul's: the anglican mother church —
    red-brick nave, twin small towers, on its cathedral hill."""
    brick = rgb(158, 92, 64)
    dark = rgb(124, 70, 48)
    slate = rgb(98, 102, 110)
    # twin small towers
    for tx in (x - 8, x + 4):
        c.fill_rect(tx, base - 11, tx + 3, base, brick)
        c.line(tx, base - 11, tx, base, dark)
        c.fill_rect(tx + 1, base - 8, tx + 2, base - 6, INK)
        c.fill_poly([(tx - 1, base - 11), (tx + 1, base - 14), (tx + 4, base - 11)], slate)
    # facade
    c.fill_rect(x - 5, base - 8, x + 4, base, brick)
    c.fill_poly([(x - 5, base - 8), (x, base - 12), (x + 4, base - 8)], slate)
    c.fill_circle(x, base - 5, 1, rgb(100, 130, 168))
    c.fill_rect(x - 1, base - 2, x + 1, base, rgb(64, 48, 34))


def draw_kasubi(c, x, base):
    """Kasubi Royal Tombs: the Buganda kings' resting place — the enormous
    thatched dome, bark-cloth traditions in vegetal perfection."""
    thatch = rgb(150, 118, 78)
    dark = rgb(116, 88, 56)
    post = rgb(140, 116, 88)
    # the enormous thatched dome — a near-hemisphere of layered thatch
    for row in range(9):
        half = 10 - int(round(abs(row - 4) * 2.4))
        if half < 1:
            half = 1
        y = base - row
        c.fill_rect(x - half, y, x + half, y, thatch)
        # the concentric thatch layering
        if row % 2 == 0:
            c.line(x - half + 1, y, x + half - 1, y, dark)
    # peak finial ring
    c.line(x, base - 9, x, base - 11, dark)
    # entrance posts at the front
    for px in (x - 3, x + 3):
        c.line(px, base - 2, px, base, post)


def draw_mandela_stadium(c, x, base):
    """Mandela National Stadium — Namboole: the rebuilt circular shell wrapped
    in black-yellow-red geometry beneath a sweeping white wave roof."""
    black = rgb(38, 40, 38)
    yellow = rgb(214, 168, 44)
    red = rgb(170, 48, 40)
    white = rgb(232, 232, 224)
    dark = rgb(104, 104, 98)
    grass = rgb(62, 126, 70)
    c.fill_ellipse(x, base - 4, 14, 5, black)
    for ox, col in ((-8, yellow), (-3, red), (2, yellow), (7, red)):
        c.fill_poly([(x + ox - 2, base - 6), (x + ox, base - 3), (x + ox + 2, base - 6)], col)
    c.fill_ellipse(x, base - 4, 9, 3, dark)
    c.fill_ellipse(x, base - 4, 6, 2, grass)
    for dx in range(-12, 13):
        lift = (dx + 12) // 6
        c.line(x + dx, base - 8 - lift, x + dx, base - 6 - lift, white)
    c.line(x - 12, base - 8, x + 12, base - 10, dark)


def draw_uganda_museum(c, x, base):
    """Uganda Museum: the oldest east african museum — long low colonial
    hall, deep veranda, hipped iron roof."""
    cream = rgb(228, 218, 198)
    dark = rgb(184, 174, 154)
    iron = rgb(148, 128, 100)
    width = 20
    x0 = x - width // 2
    c.fill_rect(x0, base - 6, x0 + width, base, cream)
    for px in range(x0 + 1, x0 + width, 3):
        c.line(px, base - 4, px, base, dark)
    for wx in range(x0 + 2, x0 + width - 1, 4):
        c.fill_rect(wx, base - 4, wx + 1, base - 2, rgb(100, 128, 148))
    c.fill_poly([(x0 - 1, base - 6), (x0 + 3, base - 9), (x0 + width - 3, base - 9), (x0 + width + 1, base - 6)], iron)
    c.line(x0 - 1, base - 6, x0 + 3, base - 9, dark)


LANDMARKS = [
    ("uganda-national-mosque", draw_uganda_national_mosque, 20),
    ("namirembe-cathedral", draw_namirembe, 56),
    ("kasubi-royal-tombs", draw_kasubi, 94),
    ("mandela-national-stadium", draw_mandela_stadium, 130),
    ("uganda-museum", draw_uganda_museum, 162),
]
