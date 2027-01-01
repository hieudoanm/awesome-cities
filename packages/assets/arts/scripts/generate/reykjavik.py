"""Bespoke landmark portraits for Reykjavík — registered into BESPOKE_LANDMARKS."""

from generate.landmark_kit import GOLD, INK, paint_dome, rgb, shade
from generate.europe_kit import stadium

CITY_ID = "reykjavik"


def draw_hallgrimskirkja(c, x, base):
    """Hallgrímskirkja: sweeping basalt-column wings around a tall stepped tower."""
    concrete = rgb(184, 184, 170)
    dark = shade(concrete, 0.55)
    # wings fall away like columnar basalt
    for ox, h in ((-8, 10), (-5, 14), (5, 14), (8, 10)):
        c.fill_rect(x + ox - 1, base - h, x + ox + 1, base, concrete)
    c.fill_rect(x - 3, base - 25, x + 3, base, concrete)
    for yy in range(base - 21, base - 4, 5):
        c.fill_rect(x - 1, yy, x + 1, yy + 2, INK)
    c.fill_poly([(x - 3, base - 25), (x, base - 31), (x + 3, base - 25)], dark)
    c.line(x - 9, base, x + 9, base, dark)


def draw_perlan(c, x, base):
    """Perlan: mirrored glass hemisphere resting on cylindrical hot-water tanks."""
    concrete = rgb(180, 178, 164)
    glass = rgb(106, 164, 186)
    dark = shade(concrete, 0.56)
    for tx in range(x - 9, x + 10, 4):
        c.fill_rect(tx, base - 9, tx + 2, base, concrete)
    paint_dome(c, x, base - 9, 8, glass, shade(glass, 0.56))
    c.line(x - 7, base - 12, x + 7, base - 12, dark)
    c.line(x - 10, base, x + 10, base, dark)


def draw_harpa(c, x, base):
    """Harpa Concert Hall: angular dark-glass volume of faceted crystalline cells."""
    glass = rgb(58, 112, 136)
    light = rgb(99, 164, 184)
    dark = shade(glass, 0.48)
    c.fill_poly([(x - 13, base - 8), (x - 7, base - 13), (x + 10, base - 11),
                 (x + 14, base - 5), (x + 14, base), (x - 13, base)], glass)
    for px in range(x - 10, x + 12, 5):
        c.line(px, base - 10, px + 4, base, light)
        c.line(px + 4, base - 10, px, base, dark)
    c.line(x - 13, base, x + 14, base, dark)


def draw_sun_voyager(c, x, base):
    """Sun Voyager: gleaming steel dream-ship skeleton with curved prow and ribs."""
    steel = rgb(174, 184, 184)
    dark = shade(steel, 0.5)
    c.line(x - 11, base - 3, x + 10, base - 3, steel)
    c.line(x - 11, base - 3, x - 14, base - 7, steel)
    c.line(x + 10, base - 3, x + 13, base - 9, steel)
    for rx in range(x - 7, x + 8, 3):
        c.line(rx, base - 3, rx + 1, base - 8, steel)
    c.line(x - 2, base - 8, x + 8, base - 8, dark)
    c.line(x - 14, base, x + 14, base, dark)


def draw_laugardalsvollur(c, x, base):
    """Laugardalsvöllur: compact open national football stadium."""
    stadium(c, x, base, rgb(166, 166, 154), fins=True)


BESPOKE = {
    CITY_ID: [
        ("hallgrimskirkja", draw_hallgrimskirkja, 20),
        ("perlan", draw_perlan, 56),
        ("harpa-concert-hall", draw_harpa, 94),
        ("sun-voyager", draw_sun_voyager, 128),
        ("laugardalsvollur", draw_laugardalsvollur, 162),
    ]
}
