"""Bespoke landmark portraits for Lome — one file per city so parallel
authoring never contends over the monolith.
"""

from generate.landmark_kit import GOLD, INK, paint_dome, rgb


CITY_ID = "lome"


def draw_sacred_heart_lome(c, x, base):
    """Sacred Heart Cathedral, Lomé: the red-brick gothic — twin spired
    towers, rose window, german colonial mass."""
    brick = rgb(160, 92, 64)
    dark = rgb(126, 70, 48)
    slate = rgb(98, 102, 110)
    # twin spired towers
    for tx in (x - 8, x + 4):
        c.fill_rect(tx, base - 12, tx + 3, base, brick)
        c.line(tx, base - 12, tx, base, dark)
        c.fill_rect(tx + 1, base - 9, tx + 2, base - 7, INK)
        c.fill_poly([(tx - 1, base - 12), (tx + 1, base - 19), (tx + 4, base - 12)], slate)
        c.line(tx - 1, base - 12, tx + 1, base - 19, dark)
    # facade + nave
    c.fill_rect(x - 5, base - 9, x + 4, base, brick)
    c.fill_poly([(x - 5, base - 9), (x, base - 13), (x + 4, base - 9)], slate)
    c.fill_circle(x, base - 6, 1, rgb(100, 130, 168))
    c.fill_rect(x - 1, base - 3, x + 1, base, rgb(64, 48, 34))


def draw_lome_grand_mosque(c, x, base):
    """Lomé Grand Mosque: the white mosque — central dome, twin minarets,
    arcaded prayer hall."""
    white = rgb(240, 238, 232)
    dark = rgb(194, 192, 186)
    green = rgb(66, 124, 92)
    c.fill_rect(x - 8, base - 5, x + 8, base, white)
    for ax in range(x - 6, x + 7, 3):
        c.fill_rect(ax, base - 3, ax + 1, base, rgb(84, 72, 58))
    paint_dome(c, x, base - 5, 3, white, dark)
    c.line(x, base - 8, x, base - 10, GOLD)
    for tx in (x - 10, x + 9):
        c.fill_rect(tx, base - 13, tx + 1, base, white)
        c.fill_rect(tx - 1, base - 9, tx + 2, base - 8, dark)
        c.fill_poly([(tx - 1, base - 13), (tx, base - 16), (tx + 2, base - 13)], green)
        c.line(tx, base - 16, tx, base - 18, GOLD)


def draw_independence_lome(c, x, base):
    """Independence Monument, Lomé: the white hands-of-freedom monument —
    tall walled enclosure with the flame-bearing figure, arched entry."""
    white = rgb(236, 234, 228)
    dark = rgb(190, 188, 182)
    # the arched enclosure wall — a tall hollow cube with open arch
    c.fill_rect(x - 5, base - 12, x + 5, base, white)
    c.line(x - 5, base - 12, x - 5, base, dark)
    c.line(x + 5, base - 12, x + 5, base, dark)
    # the tall arch opening through it
    c.fill_rect(x - 1, base - 6, x + 1, base, rgb(70, 62, 52))
    c.fill_circle(x, base - 6, 1, rgb(70, 62, 52))
    # cornice lines
    c.line(x - 5, base - 12, x + 5, base - 12, dark)
    c.line(x - 5, base - 10, x + 5, base - 10, dark)
    # flame figure atop — small silhouette with raised torch
    c.fill_rect(x - 1, base - 15, x, base - 12, white)
    c.line(x, base - 15, x, base - 17, GOLD)


def draw_kegue(c, x, base):
    """Stade de Kégué: the national bowl — continuous ring, sweeping
    white cantilevered roof."""
    white = rgb(228, 230, 232)
    dark = rgb(182, 186, 192)
    width = 26
    x0 = x - width // 2
    c.fill_rect(x0 + 2, base - 5, x0 + width - 2, base, rgb(96, 102, 112))
    c.fill_rect(x0 + 3, base - 4, x0 + width - 3, base, white)
    c.line(x0 + 3, base - 2, x0 + width - 3, base - 2, dark)
    c.fill_ellipse(x, base - 8, width // 2 - 1, 2, white)
    c.line(x0 + 2, base - 8, x0 + width - 2, base - 8, dark)


def draw_togo_museum(c, x, base):
    """Togo National Museum: the modernist pavilion — white block, deep
    colonnade, wide low-pitched roof."""
    white = rgb(230, 226, 216)
    dark = rgb(186, 180, 170)
    terra = rgb(170, 100, 70)
    width = 18
    x0 = x - width // 2
    c.fill_rect(x0, base - 6, x0 + width, base, white)
    for cx in range(x0 + 1, x0 + width - 1, 3):
        c.fill_rect(cx, base - 4, cx + 1, base, rgb(76, 64, 50))
    c.fill_poly([(x0 - 1, base - 6), (x, base - 10), (x0 + width + 1, base - 6)], terra)
    c.line(x0 - 1, base - 6, x, base - 10, dark)


LANDMARKS = [
    ("sacred-heart-cathedral-lome", draw_sacred_heart_lome, 20),
    ("lome-grand-mosque", draw_lome_grand_mosque, 56),
    ("independence-monument-lome", draw_independence_lome, 94),
    ("stade-de-kegue", draw_kegue, 130),
    ("togo-national-museum", draw_togo_museum, 162),
]
