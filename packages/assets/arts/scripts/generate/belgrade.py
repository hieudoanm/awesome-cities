"""Bespoke landmark portraits for Belgrade — registered into BESPOKE_LANDMARKS."""

from generate.landmark_kit import GOLD, INK, paint_dome, rgb, shade
from generate.europe_kit import fortress, stadium, tower

CITY_ID = "belgrade"


def draw_kalemegdan(c, x, base):
    """Kalemegdan Fortress: heavy riverside ramparts, gate towers and upper park walls."""
    fortress(c, x, base, rgb(160, 136, 100), towers=3, height=10)


def draw_saint_sava(c, x, base):
    """Church of Saint Sava: monumental white Serbian Orthodox church with a
    vast central green dome and four smaller cupolas."""
    white = rgb(214, 210, 194)
    green = rgb(76, 124, 92)
    dark = shade(white, 0.58)
    c.fill_rect(x - 10, base - 11, x + 10, base, white)
    c.fill_rect(x - 4, base - 17, x + 4, base - 11, white)
    paint_dome(c, x, base - 17, 6, green, shade(green, 0.55))
    for ox in (-8, 8):
        c.fill_rect(x + ox - 1, base - 14, x + ox + 1, base - 11, white)
        paint_dome(c, x + ox, base - 14, 3, green, shade(green, 0.55))
    c.fill_rect(x - 2, base - 5, x + 2, base, INK)
    c.line(x - 10, base, x + 10, base, dark)


def draw_avala(c, x, base):
    """Avala Tower: tall tripod television tower with small stacked pod."""
    concrete = rgb(160, 166, 160)
    dark = shade(concrete, 0.54)
    c.line(x, base - 5, x, base - 31, concrete)
    c.line(x, base - 6, x - 6, base, concrete)
    c.line(x, base - 6, x + 6, base, concrete)
    c.fill_rect(x - 3, base - 24, x + 3, base - 21, concrete)
    c.fill_rect(x - 2, base - 23, x + 2, base - 22, INK)
    c.line(x, base - 31, x, base - 34, dark)


def draw_gardos(c, x, base):
    """Gardoš Tower: red-brick romantic tower with crenellations and pointed cap."""
    brick = rgb(152, 72, 54)
    dark = shade(brick, 0.52)
    c.fill_rect(x - 4, base - 19, x + 4, base, brick)
    for bx in range(x - 3, x + 4, 2):
        c.set(bx, base - 20, brick)
    c.fill_rect(x - 1, base - 14, x + 1, base - 10, INK)
    c.fill_poly([(x - 4, base - 19), (x, base - 26), (x + 4, base - 19)], dark)
    c.line(x - 4, base, x + 4, base, dark)


def draw_red_star(c, x, base):
    """Red Star Stadium: enormous open Marakana bowl with steep concrete tiers."""
    concrete = rgb(166, 160, 144)
    stadium(c, x, base, concrete, fins=False)
    c.line(x - 12, base - 5, x + 12, base - 5, shade(concrete, 0.52))


BESPOKE = {
    CITY_ID: [
        ("kalemegdan-fortress", draw_kalemegdan, 20),
        ("church-of-saint-sava", draw_saint_sava, 56),
        ("avala-tower", draw_avala, 94),
        ("gardos-tower", draw_gardos, 128),
        ("red-star-stadium", draw_red_star, 162),
    ]
}
