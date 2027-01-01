"""Bespoke landmark portraits for Bern — registered into BESPOKE_LANDMARKS."""

from generate.landmark_kit import GOLD, INK, paint_dome, rgb, shade
from generate.europe_kit import cathedral, palace, stadium, tower

CITY_ID = "bern"


def draw_zytglogge(c, x, base):
    """Zytglogge: medieval clock tower with large gold dial and small roof turret."""
    stone = rgb(170, 138, 94)
    dark = shade(stone, 0.55)
    c.fill_rect(x - 4, base - 22, x + 4, base, stone)
    c.fill_circle(x, base - 14, 3, GOLD)
    c.set(x, base - 14, INK)
    c.fill_rect(x - 3, base - 25, x + 3, base - 22, stone)
    c.fill_poly([(x - 4, base - 25), (x, base - 30), (x + 4, base - 25)], dark)
    c.line(x - 4, base, x + 4, base, dark)


def draw_federal_palace(c, x, base):
    """Federal Palace of Switzerland: broad parliament facade crowned by the
    green central dome."""
    stone = rgb(196, 174, 132)
    green = rgb(76, 126, 94)
    palace(c, x, base, stone, width=29, height=8, columns=True, pediment=False)
    c.fill_rect(x - 4, base - 12, x + 4, base - 8, stone)
    paint_dome(c, x, base - 12, 5, green, shade(green, 0.58))


def draw_minster(c, x, base):
    """Bern Minster: Switzerland's tallest Gothic cathedral tower over a dark nave."""
    stone = rgb(178, 146, 102)
    cathedral(c, x, base, stone, spires=0, height=14)
    c.fill_rect(x - 3, base - 26, x + 3, base - 10, stone)
    c.fill_rect(x - 1, base - 20, x + 1, base - 15, INK)
    c.fill_poly([(x - 3, base - 26), (x, base - 34), (x + 3, base - 26)], shade(stone, 0.5))


def draw_wankdorf(c, x, base):
    """Wankdorf Stadium: neat modern Swiss football bowl with continuous roof."""
    stadium(c, x, base, rgb(170, 170, 158), accent=rgb(216, 216, 202), fins=False)


def draw_nydegg(c, x, base):
    """Nydegg Church: compact stone church with steep roof and slender spire."""
    cathedral(c, x, base, rgb(174, 140, 98), spires=1, height=13)


BESPOKE = {
    CITY_ID: [
        ("zytglogge", draw_zytglogge, 20),
        ("federal-palace-of-switzerland", draw_federal_palace, 56),
        ("bern-minster", draw_minster, 94),
        ("wankdorf-stadium", draw_wankdorf, 128),
        ("nydegg-church", draw_nydegg, 162),
    ]
}
