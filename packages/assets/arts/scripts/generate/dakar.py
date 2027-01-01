"""Bespoke landmark portraits for Dakar — one file per city so parallel
authoring never contends over the monolith.
"""

from generate.landmark_kit import GOLD, INK, paint_dome, rgb


CITY_ID = "dakar"


def draw_african_renaissance(c, x, base):
    """African Renaissance Monument: the colossal bronze — man, woman and
    child striding forward-upward, the pointing arm sweeping the sky."""
    bronze = rgb(146, 104, 60)
    dark = rgb(112, 78, 44)
    light = rgb(172, 128, 80)
    # the striding man — tall forward-leaning figure
    c.fill_poly([(x - 2, base), (x - 1, base - 8), (x - 2, base - 14), (x, base - 14), (x + 1, base - 8), (x + 2, base)], bronze)
    # torso + head
    c.fill_rect(x - 2, base - 16, x + 1, base - 14, bronze)
    c.set(x - 1, base - 17, bronze)
    # the pointing arm — sweeping up and forward
    c.line(x - 1, base - 15, x - 6, base - 19, bronze)
    c.line(x - 5, base - 18, x - 7, base - 20, light)
    # the woman at his side — smaller figure
    c.fill_poly([(x + 3, base), (x + 3, base - 6), (x + 4, base - 10), (x + 5, base - 10), (x + 6, base - 6), (x + 6, base)], bronze)
    c.set(x + 4, base - 11, bronze)
    # the child raised on the arm — tiny figure high up
    c.fill_rect(x - 8, base - 21, x - 7, base - 19, bronze)
    c.set(x - 8, base - 22, light)
    # the hill mound
    c.fill_rect(x - 6, base - 1, x + 8, base, dark)


def draw_grand_mosque_dakar(c, x, base):
    """Grand Mosque of Dakar: the white-and-green landmark — tall square
    minaret with green tile cap, arcaded prayer hall, white dome."""
    white = rgb(238, 236, 230)
    dark = rgb(192, 190, 184)
    green = rgb(64, 124, 92)
    # arcaded prayer hall
    c.fill_rect(x - 8, base - 6, x + 4, base, white)
    for ax in range(x - 7, x + 3, 3):
        c.fill_rect(ax, base - 4, ax + 1, base, rgb(80, 68, 54))
    paint_dome(c, x - 2, base - 6, 3, white, dark)
    c.line(x - 2, base - 9, x - 2, base - 11, GOLD)
    # tall square minaret with green cap
    tx = x + 7
    c.fill_rect(tx - 2, base - 16, tx + 2, base, white)
    c.line(tx - 2, base - 16, tx - 2, base, dark)
    c.line(tx + 2, base - 16, tx + 2, base, dark)
    c.fill_rect(tx - 1, base - 12, tx + 1, base - 10, rgb(80, 68, 54))
    # green tiled lantern
    c.fill_rect(tx - 2, base - 19, tx + 2, base - 16, green)
    c.line(tx, base - 19, tx, base - 21, GOLD)


def draw_dakar_cathedral(c, x, base):
    """Cathedral of Our Lady of Victories: the sandstone basilica —
    twin square towers with domelets, deep recessed portal."""
    stone = rgb(214, 190, 148)
    dark = rgb(172, 150, 112)
    slate = rgb(100, 104, 112)
    # twin square towers
    for tx in (x - 8, x + 4):
        c.fill_rect(tx, base - 12, tx + 3, base, stone)
        c.line(tx, base - 12, tx, base, dark)
        c.line(tx + 3, base - 12, tx + 3, base, dark)
        c.fill_rect(tx + 1, base - 9, tx + 2, base - 7, INK)
        paint_dome(c, tx + 1, base - 12, 2, slate, dark)
    # facade body
    c.fill_rect(x - 5, base - 9, x + 4, base, stone)
    c.fill_poly([(x - 5, base - 9), (x, base - 13), (x + 4, base - 9)], slate)
    # deep recessed portal
    c.fill_rect(x - 1, base - 4, x + 1, base, rgb(70, 58, 44))
    c.fill_circle(x, base - 4, 1, rgb(70, 58, 44))


def draw_black_civilisations(c, x, base):
    """Museum of Black Civilisations: the modern white drum — circular
    exhibition hall with the wide overhanging disc roof."""
    white = rgb(232, 232, 228)
    dark = rgb(186, 186, 182)
    glass = rgb(110, 146, 170)
    # circular drum — the curved white wall
    c.fill_ellipse(x, base - 3, 9, 3, white)
    c.fill_rect(x - 9, base - 3, x + 9, base, white)
    # glazing band
    c.line(x - 8, base - 2, x + 8, base - 2, glass)
    # wide overhanging disc roof
    c.fill_ellipse(x, base - 7, 11, 3, white)
    c.line(x - 10, base - 6, x + 10, base - 6, dark)


def draw_leopold_senghor(c, x, base):
    """Stade Léopold Sédar Senghor: the Dakar bowl — continuous ring,
    cantilevered main-stand roof, floodlight masts."""
    concrete = rgb(198, 196, 190)
    dark = rgb(158, 156, 150)
    width = 28
    x0 = x - width // 2
    c.fill_rect(x0 + 2, base - 5, x0 + width - 2, base, concrete)
    c.fill_rect(x0 + 4, base - 7, x0 + width - 4, base - 5, rgb(94, 100, 110))
    c.line(x0 + 2, base - 2, x0 + width - 2, base - 2, dark)
    c.fill_rect(x - 8, base - 10, x + 8, base - 9, concrete)
    c.line(x - 8, base - 10, x + 8, base - 10, dark)


LANDMARKS = [
    ("african-renaissance-monument", draw_african_renaissance, 20),
    ("grand-mosque-of-dakar", draw_grand_mosque_dakar, 56),
    ("cathedral-of-our-lady-of-victories", draw_dakar_cathedral, 94),
    ("museum-of-black-civilisations", draw_black_civilisations, 130),
    ("stade-leopold-senghor", draw_leopold_senghor, 162),
]
