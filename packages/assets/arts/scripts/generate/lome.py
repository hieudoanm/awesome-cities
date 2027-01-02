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
    """Lome Grand Mosque: the central mosque's white prayer hall, green dome
    and tall square Sahelian minaret with projecting balcony bands."""
    white = rgb(238, 236, 218)
    green = rgb(56, 126, 88)
    dark = rgb(72, 64, 50)
    c.fill_rect(x - 11, base - 8, x + 11, base, white)
    for cx in (x - 6, x, x + 6):
        c.fill_circle(cx, base - 5, 2, INK)
        c.fill_rect(cx - 2, base - 5, cx + 2, base, INK)
    c.fill_circle(x, base - 11, 4, green)
    c.fill_rect(x - 4, base - 11, x + 4, base - 8, green)
    c.line(x, base - 15, x, base - 18, GOLD)
    # dominant square minaret at one corner, unlike a pencil Ottoman shaft
    c.fill_rect(x + 10, base - 24, x + 14, base, white)
    for yy in (base - 18, base - 13):
        c.fill_rect(x + 9, yy, x + 15, yy + 1, green)
    c.fill_poly([(x + 9, base - 24), (x + 12, base - 29), (x + 15, base - 24)], green)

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
    """Stade de Kegue: Lome's national stadium — open oval with a white covered
    grandstand and Togolese red-yellow-green rim accents."""
    concrete = rgb(170, 166, 148)
    red = rgb(190, 54, 40)
    yellow = rgb(226, 176, 52)
    green = rgb(58, 132, 72)
    c.fill_ellipse(x, base - 5, 14, 6, concrete)
    c.fill_ellipse(x, base - 5, 11, 4, red)
    c.fill_ellipse(x, base - 5, 8, 3, green)
    c.fill_rect(x - 8, base - 5, x + 8, base - 3, green)
    c.line(x - 10, base - 7, x + 10, base - 7, yellow)
    # prominent cantilevered main-stand roof
    c.fill_poly([(x - 11, base - 10), (x + 2, base - 13), (x + 10, base - 10), (x + 9, base - 8), (x - 10, base - 8)], rgb(232, 232, 220))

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
