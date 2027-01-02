"""Bespoke landmark portraits for Ouagadougou — one file per city so
parallel authoring never contends over the monolith.
"""

from generate.landmark_kit import GOLD, INK, paint_dome, rgb


CITY_ID = "ouagadougou"


def draw_ouaga_cathedral(c, x, base):
    """Ouagadougou Cathedral — Immaculate Conception: the red-brick
    basilica — twin square towers, deep portal, mission gothic."""
    brick = rgb(164, 96, 64)
    dark = rgb(128, 72, 46)
    slate = rgb(96, 100, 108)
    # twin square towers
    for tx in (x - 8, x + 4):
        c.fill_rect(tx, base - 13, tx + 3, base, brick)
        c.line(tx, base - 13, tx, base, dark)
        c.line(tx + 3, base - 13, tx + 3, base, dark)
        c.fill_rect(tx + 1, base - 10, tx + 2, base - 7, INK)
        c.fill_poly([(tx - 1, base - 13), (tx + 1, base - 16), (tx + 4, base - 13)], slate)
    # facade + nave
    c.fill_rect(x - 5, base - 9, x + 4, base, brick)
    c.fill_poly([(x - 5, base - 9), (x, base - 13), (x + 4, base - 9)], slate)
    c.fill_rect(x - 1, base - 4, x + 1, base, rgb(64, 48, 34))
    c.fill_circle(x, base - 6, 1, rgb(100, 130, 168))


def draw_ouaga_grand_mosque(c, x, base):
    """Grand Mosque of Ouagadougou: the Sahelian-modern mosque — white
    mass, central dome, twin minarets with green caps."""
    white = rgb(238, 236, 230)
    dark = rgb(192, 190, 184)
    green = rgb(66, 124, 92)
    c.fill_rect(x - 8, base - 6, x + 8, base, white)
    for ax in range(x - 6, x + 7, 3):
        c.fill_rect(ax, base - 4, ax + 1, base, rgb(84, 72, 58))
    paint_dome(c, x, base - 6, 3, white, dark)
    c.line(x, base - 9, x, base - 11, GOLD)
    for tx in (x - 10, x + 9):
        c.fill_rect(tx, base - 13, tx + 1, base, white)
        c.fill_rect(tx - 1, base - 9, tx + 2, base - 8, dark)
        c.fill_poly([(tx - 1, base - 13), (tx, base - 16), (tx + 2, base - 13)], green)
        c.line(tx, base - 16, tx, base - 18, GOLD)


def draw_national_heroes(c, x, base):
    """Monument of National Heroes: the martyr's memorial — towering
    white pylon with the flame crown, flanked by lower stelae."""
    white = rgb(234, 232, 226)
    dark = rgb(188, 186, 180)
    # central pylon — tall tapering blade
    c.fill_poly([(x - 3, base), (x - 1, base - 20), (x + 1, base - 20), (x + 3, base)], white)
    c.line(x - 3, base, x - 1, base - 20, dark)
    c.line(x + 3, base, x + 1, base - 20, dark)
    # flame crown
    c.fill_poly([(x - 2, base - 20), (x, base - 24), (x + 2, base - 20)], GOLD)
    # flanking stelae — smaller angled slabs
    for sx in (-7, 5):
        c.fill_poly([(x + sx, base), (x + sx + 1, base - 10), (x + sx + 3, base - 10), (x + sx + 3, base)], white)
        c.line(x + sx, base, x + sx + 1, base - 10, dark)


def draw_4_aout(c, x, base):
    """Stade du 4 Août: Ouagadougou's national concrete bowl — weathered open
    ring, roofed west grandstand and seating flashes in Burkina red, green and gold."""
    concrete = rgb(188, 174, 150)
    dark = rgb(124, 112, 94)
    red = rgb(166, 52, 42)
    green = rgb(70, 132, 78)
    gold = rgb(204, 160, 52)
    grass = rgb(64, 126, 70)
    c.fill_ellipse(x, base - 4, 14, 5, concrete)
    c.fill_ellipse(x, base - 4, 11, 3, dark)
    c.fill_ellipse(x - 4, base - 4, 5, 2, red)
    c.fill_ellipse(x + 3, base - 4, 5, 2, green)
    c.fill_ellipse(x, base - 4, 6, 1, grass)
    c.fill_rect(x - 8, base - 10, x + 8, base - 8, concrete)
    c.fill_poly([(x - 8, base - 10), (x, base - 12), (x + 8, base - 10)], rgb(216, 210, 194))
    c.line(x - 8, base - 10, x + 8, base - 10, gold)
    for px in range(x - 12, x + 13, 4):
        c.line(px, base - 5, px, base, dark)


def draw_ouaga_city_hall(c, x, base):
    """Ouagadougou City Hall: the modern civic block — white concrete,
    brise-soleil grid, small clock pediment."""
    white = rgb(232, 230, 224)
    dark = rgb(186, 184, 178)
    width = 18
    x0 = x - width // 2
    c.fill_rect(x0, base - 8, x0 + width, base, white)
    # brise-soleil grid
    for gx in range(x0 + 2, x0 + width - 1, 3):
        for gy in range(base - 2, base - 7, -2):
            c.set(gx, gy, rgb(90, 84, 76))
    # central pediment + clock
    c.fill_poly([(x - 3, base - 8), (x, base - 11), (x + 3, base - 8)], white)
    c.fill_circle(x, base - 8, 1, rgb(248, 244, 232))
    c.set(x, base - 8, INK)
    c.line(x - 3, base - 8, x, base - 11, dark)


LANDMARKS = [
    ("ouagadougou-cathedral", draw_ouaga_cathedral, 20),
    ("grand-mosque-of-ouagadougou", draw_ouaga_grand_mosque, 56),
    ("monument-of-national-heroes", draw_national_heroes, 94),
    ("stade-du-4-aout", draw_4_aout, 130),
    ("ouagadougou-city-hall", draw_ouaga_city_hall, 162),
]
