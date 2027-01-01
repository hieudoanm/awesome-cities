"""Bespoke landmark portraits for Barcelona — registered into BESPOKE_LANDMARKS."""

from generate.landmark_kit import GOLD, INK, rgb, shade
from generate.europe_kit import cathedral, fortress, stadium

CITY_ID = "barcelona"


def draw_sagrada(c, x, base):
    """Sagrada Família: a forest of tapering sand-colored spires with open
    lattice tips and clustered pinnacles."""
    stone = rgb(190, 146, 98)
    dark = shade(stone, 0.55)
    c.fill_rect(x - 9, base - 11, x + 9, base, stone)
    for tx, h in ((-8, 20), (-4, 25), (0, 29), (4, 24), (8, 19)):
        c.fill_poly([(x + tx - 2, base), (x + tx - 1, base - h),
                     (x + tx + 1, base - h), (x + tx + 2, base)], stone)
        c.line(x + tx, base - h, x + tx, base - h - 4, dark)
        c.set(x + tx, base - h - 5, GOLD)
    for wx in (-5, 0, 5):
        c.fill_rect(x + wx - 1, base - 8, x + wx + 1, base - 3, INK)
    c.line(x - 10, base, x + 10, base, dark)


def draw_camp_nou(c, x, base):
    """Camp Nou: vast steep football bowl with deep open rim."""
    concrete = rgb(168, 160, 142)
    stadium(c, x, base, concrete, fins=False)
    c.fill_rect(x - 12, base - 11, x + 12, base - 9, shade(concrete, 0.52))
    c.line(x - 13, base - 3, x + 13, base - 3, shade(concrete, 0.58))


def draw_torre_glories(c, x, base):
    """Torre Glòries: smooth glass bullet tower in blue and red facets."""
    blue = rgb(52, 116, 168)
    red = rgb(164, 58, 66)
    dark = shade(blue, 0.5)
    c.fill_poly([(x - 5, base), (x - 5, base - 18), (x - 3, base - 25),
                 (x, base - 29), (x + 3, base - 25), (x + 5, base - 18),
                 (x + 5, base)], blue)
    for yy in range(base - 23, base - 3, 5):
        c.line(x - 4, yy, x + 4, yy, dark)
    c.line(x + 2, base - 24, x + 4, base - 4, red)
    c.line(x - 5, base, x + 5, base, dark)


def draw_cathedral(c, x, base):
    """Barcelona Cathedral: Catalan Gothic front with central spire and side pinnacles."""
    stone = rgb(172, 140, 98)
    dark = shade(stone, 0.55)
    cathedral(c, x, base, stone, spires=0, height=14)
    c.fill_rect(x - 2, base - 23, x + 2, base - 10, stone)
    c.fill_poly([(x - 3, base - 23), (x, base - 30), (x + 3, base - 23)], dark)
    for tx in (x - 8, x + 8):
        c.fill_poly([(tx - 1, base - 13), (tx, base - 19), (tx + 1, base - 13)], dark)


def draw_montjuic(c, x, base):
    """Montjuïc Castle: low hilltop fortress ring with angular bastions."""
    hill = rgb(88, 112, 68)
    stone = rgb(164, 142, 102)
    c.fill_poly([(x - 14, base), (x - 7, base - 5), (x + 7, base - 5),
                 (x + 14, base)], hill)
    fortress(c, x, base - 1, stone, towers=2, height=8)


BESPOKE = {
    CITY_ID: [
        ("sagrada-familia", draw_sagrada, 20),
        ("camp-nou", draw_camp_nou, 56),
        ("torre-glories", draw_torre_glories, 94),
        ("barcelona-cathedral", draw_cathedral, 128),
        ("montjuic-castle", draw_montjuic, 162),
    ]
}
