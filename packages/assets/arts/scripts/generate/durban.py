"""Bespoke landmark portraits for Durban — one file per city so parallel
authoring never contends over the monolith.
"""

from generate.landmark_kit import GOLD, INK, rgb


CITY_ID = "durban"


def draw_moses_mabhida(c, x, base):
    """Moses Mabhida Stadium: the 2010 world cup icon — the enormous
    steel arch soaring over the bowl, the cable car climbing its span,
    the suspended roof."""
    white = rgb(230, 232, 234)
    dark = rgb(184, 188, 194)
    steel = rgb(150, 156, 164)
    width = 26
    x0 = x - width // 2
    # the bowl
    c.fill_rect(x0 + 2, base - 5, x0 + width - 2, base, white)
    c.fill_rect(x0 + 4, base - 7, x0 + width - 4, base - 5, rgb(96, 102, 112))
    # the enormous arch — one sweeping parabola over everything
    # drawn as stepped segments climbing then falling
    arch = [
        (x0 + 1, base - 5), (x0 + 4, base - 8), (x - 3, base - 11),
        (x, base - 13), (x + 3, base - 11), (x0 + width - 4, base - 8),
        (x0 + width - 1, base - 5),
    ]
    for i in range(len(arch) - 1):
        c.line(arch[i][0], arch[i][1], arch[i + 1][0], arch[i + 1][1], steel)
        c.line(arch[i][0], arch[i][1] + 1, arch[i + 1][0], arch[i + 1][1] + 1, steel)
    # the cable car — the small pod climbing the arch
    c.set(x - 2, base - 11, rgb(190, 76, 56))


def draw_durban_city_hall(c, x, base):
    """Durban City Hall: the edwardian baroque pile — copper-domed
    central mass, colonnaded facade, sculptural skyline."""
    cream = rgb(226, 214, 188)
    dark = rgb(180, 168, 144)
    copper = rgb(108, 148, 122)
    width = 18
    x0 = x - width // 2
    c.fill_rect(x0, base - 8, x0 + width, base, cream)
    # colonnade
    for px in range(x0 + 1, x0 + width, 3):
        c.line(px, base - 6, px, base, dark)
    c.fill_rect(x - 1, base - 4, x + 1, base, INK)
    # the central copper dome
    c.fill_rect(x - 3, base - 9, x + 3, base - 8, cream)
    c.fill_ellipse(x, base - 9, 3, 2, copper)
    c.line(x, base - 11, x, base - 13, GOLD)
    # corner pavilions
    for px in (x0, x0 + width - 2):
        c.fill_rect(px, base - 9, px + 2, base - 8, cream)
        c.fill_poly([(px, base - 9), (px + 1, base - 11), (px + 2, base - 9)], copper)


def draw_kwa_muhle(c, x, base):
    """Kwa Muhle Museum: the old native administration building — the
    long colonial arcade where the apartheid machinery is remembered."""
    cream = rgb(228, 218, 198)
    dark = rgb(184, 174, 154)
    iron = rgb(148, 128, 100)
    width = 18
    x0 = x - width // 2
    c.fill_rect(x0, base - 6, x0 + width, base, cream)
    # the long arcade
    for ax in range(x0 + 1, x0 + width, 3):
        c.fill_rect(ax, base - 3, ax, base, INK)
        c.set(ax, base - 4, INK)
    c.fill_poly([(x0 - 1, base - 6), (x0 + 3, base - 9), (x0 + width - 3, base - 9), (x0 + width + 1, base - 6)], iron)


def draw_wilson_wharf(c, x, base):
    """Wilson's Wharf Tower: the harbor-side observation tower — the
    white mast with the crow's-nest deck over the yacht basin."""
    white = rgb(236, 238, 240)
    dark = rgb(190, 194, 198)
    water = rgb(96, 132, 164)
    c.fill_rect(x - 8, base - 1, x + 8, base, water)
    # the tapering mast
    c.fill_poly([(x - 1, base), (x, base - 14), (x + 1, base)], white)
    c.line(x - 1, base, x, base - 14, dark)
    c.line(x + 1, base, x, base - 14, dark)
    # the crow's-nest deck — the circular platform
    c.fill_rect(x - 3, base - 12, x + 3, base - 11, white)
    c.line(x - 3, base - 12, x + 3, base - 12, dark)
    c.fill_rect(x - 2, base - 14, x + 2, base - 12, rgb(110, 146, 170))


def draw_emmanuel_cathedral(c, x, base):
    """Emmanuel Cathedral, Durban: the catholic cathedral — twin towers,
    red-brick gothic."""
    brick = rgb(166, 98, 66)
    dark = rgb(128, 74, 50)
    slate = rgb(96, 100, 108)
    for tx in (x - 8, x + 4):
        c.fill_rect(tx, base - 11, tx + 3, base, brick)
        c.line(tx, base - 11, tx, base, dark)
        c.fill_rect(tx + 1, base - 8, tx + 2, base - 6, INK)
        c.fill_poly([(tx - 1, base - 11), (tx + 1, base - 15), (tx + 4, base - 11)], slate)
    c.fill_rect(x - 5, base - 8, x + 4, base, brick)
    c.fill_poly([(x - 5, base - 8), (x, base - 12), (x + 4, base - 8)], slate)
    c.fill_circle(x, base - 5, 1, rgb(100, 130, 168))
    c.fill_rect(x - 1, base - 2, x + 1, base, rgb(64, 48, 34))


LANDMARKS = [
    ("moses-mabhida-stadium", draw_moses_mabhida, 20),
    ("durban-city-hall", draw_durban_city_hall, 56),
    ("kwa-muhle-museum", draw_kwa_muhle, 94),
    ("wilson-wharf-tower", draw_wilson_wharf, 130),
    ("emmanuel-cathedral", draw_emmanuel_cathedral, 162),
]
