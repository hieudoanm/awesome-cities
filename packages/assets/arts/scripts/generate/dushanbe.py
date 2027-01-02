"""Bespoke landmark portraits for Dushanbe — one file per city so
parallel authoring never contends over the monolith.
"""

from generate.landmark_kit import GOLD, INK, rgb


CITY_ID = "dushanbe"


def draw_dushanbe_flagpole(c, x, base):
    """Dushanbe Flagpole: the tallest flagpole on earth — the slender
    white mast rising impossibly high, the giant tajik flag streaming."""
    white = rgb(238, 238, 234)
    dark = rgb(192, 192, 188)
    red = rgb(200, 60, 50)
    whitef = rgb(244, 244, 240)
    green = rgb(74, 130, 86)
    c.fill_poly([(x - 1, base), (x, base - 22), (x, base)], white)
    c.line(x - 1, base, x, base - 22, dark)
    c.line(x, base, x, base - 22, dark)
    c.fill_rect(x - 3, base - 2, x + 3, base, white)
    c.line(x - 3, base - 2, x + 3, base - 2, dark)
    for i, col in enumerate((red, whitef, green)):
        c.fill_rect(x + 1, base - 21 + i, x + 5, base - 21 + i, col)
    c.set(x, base - 23, GOLD)


def draw_palace_of_nations(c, x, base):
    """Palace of Nations — Kohi Millat: the presidential complex —
    monumental marble mass, grand columned portico, flag crowning."""
    marble = rgb(236, 234, 228)
    dark = rgb(190, 188, 182)
    width = 20
    x0 = x - width // 2
    c.fill_rect(x0, base - 8, x0 + width, base, marble)
    for px in range(x0 + 1, x0 + width, 2):
        c.line(px, base - 6, px, base, dark)
    c.fill_rect(x0 - 1, base - 9, x0 + width + 1, base - 8, marble)
    c.line(x0 - 1, base - 9, x0 + width + 1, base - 9, dark)
    c.fill_rect(x - 1, base - 4, x + 1, base, INK)
    c.fill_poly([(x - 4, base - 9), (x, base - 11), (x + 4, base - 9)], marble)
    c.line(x, base - 11, x, base - 15, rgb(110, 110, 110))
    c.fill_rect(x, base - 15, x + 2, base - 14, rgb(200, 60, 50))


def draw_haji_yakoub(c, x, base):
    """Haji Yakoub Mosque: the oldest mosque of dushanbe — the ornate
    blue-domed prayer hall, twin portal minarets, tile-covered."""
    cream = rgb(236, 228, 208)
    dark = rgb(188, 180, 160)
    blue = rgb(80, 118, 168)
    teal = rgb(84, 140, 132)
    c.fill_rect(x - 8, base - 6, x + 8, base, cream)
    c.line(x - 8, base - 6, x + 8, base - 6, dark)
    c.fill_rect(x - 2, base - 8, x + 2, base - 6, cream)
    c.fill_ellipse(x, base - 8, 3, 2, blue)
    c.line(x, base - 10, x, base - 12, GOLD)
    c.line(x - 8, base - 3, x + 8, base - 3, teal)
    for wx in range(x - 6, x + 7, 3):
        c.fill_rect(wx, base - 5, wx, base - 4, INK)
    for tx in (x - 9, x + 8):
        c.fill_rect(tx, base - 12, tx + 1, base, cream)
        c.fill_rect(tx, base - 8, tx + 1, base - 7, teal)
        c.fill_poly([(tx - 1, base - 12), (tx, base - 15), (tx + 2, base - 12)], blue)


def draw_rudaki(c, x, base):
    """Rudaki Monument: the persian poet's memorial — the seated bronze
    poet beneath the great tiled arch-canopy, rudaki avenue's heart."""
    bronze = rgb(108, 96, 66)
    cream = rgb(236, 228, 208)
    blue = rgb(80, 118, 168)
    teal = rgb(84, 140, 132)
    dark = rgb(188, 180, 160)
    c.fill_poly([(x - 5, base), (x - 5, base - 10), (x, base - 13), (x + 5, base - 10), (x + 5, base), (x + 3, base), (x + 3, base - 9), (x, base - 11), (x - 3, base - 9), (x - 3, base)], cream)
    c.line(x - 5, base - 10, x, base - 13, dark)
    c.line(x, base - 13, x + 5, base - 10, dark)
    c.line(x - 5, base - 9, x - 3, base - 10, teal)
    c.line(x + 3, base - 10, x + 5, base - 9, teal)
    c.set(x - 2, base - 12, blue)
    c.set(x + 2, base - 12, blue)
    c.fill_rect(x - 1, base - 3, x + 1, base, bronze)
    c.set(x, base - 4, bronze)


def draw_pamir_stadium(c, x, base):
    """Pamir Stadium: Dushanbe's national bowl — blue-and-white seats beneath
    the jagged snowline of the surrounding Pamir foothills."""
    blue = rgb(58, 104, 170)
    white = rgb(232, 234, 226)
    concrete = rgb(176, 174, 160)
    green = rgb(58, 132, 72)
    # stark mountain ridge rising behind the open stadium
    c.fill_poly([(x - 15, base - 7), (x - 9, base - 15), (x - 4, base - 9), (x + 2, base - 14), (x + 9, base - 8), (x + 15, base - 12), (x + 15, base - 6), (x - 15, base - 6)], rgb(126, 142, 146))
    c.fill_poly([(x - 9, base - 15), (x - 7, base - 12), (x - 10, base - 12)], white)
    c.fill_poly([(x + 2, base - 14), (x + 4, base - 11), (x, base - 11)], white)
    # open oval with a blue seating band
    c.fill_ellipse(x, base - 4, 13, 5, concrete)
    c.fill_ellipse(x, base - 4, 10, 4, blue)
    c.fill_ellipse(x, base - 4, 7, 2, green)
    c.fill_rect(x - 7, base - 4, x + 7, base - 2, green)
    c.line(x - 11, base - 7, x + 11, base - 7, white)

LANDMARKS = [
    ("dushanbe-flagpole-monument", draw_dushanbe_flagpole, 20),
    ("palace-of-nations-dushanbe", draw_palace_of_nations, 56),
    ("haji-yakoub-mosque", draw_haji_yakoub, 94),
    ("rudaki-monument", draw_rudaki, 130),
    ("pamir-stadium", draw_pamir_stadium, 162),
]
