"""Bespoke landmark portraits for Oslo — registered into BESPOKE_LANDMARKS."""

from generate.landmark_kit import INK, rgb, shade
from generate.europe_kit import fortress, obelisk, opera_modern, palace

CITY_ID = "oslo"


def draw_opera(c, x, base):
    """Oslo Opera House: white marble planes sloping down into the fjord."""
    opera_modern(c, x, base, rgb(226, 226, 216))
    c.line(x - 11, base - 3, x + 10, base - 7, shade(rgb(226, 226, 216), 0.68))


def draw_akershus(c, x, base):
    """Akershus Fortress: medieval stone walls and squat towers above the harbor."""
    fortress(c, x, base, rgb(150, 132, 102), towers=3, height=9)


def draw_royal_palace(c, x, base):
    """Royal Palace Oslo: long pale neoclassical facade with central portico."""
    palace(c, x, base, rgb(210, 188, 142), width=29, height=8, columns=True)


def draw_city_hall(c, x, base):
    """Oslo City Hall: severe brick civic block with two massive square towers."""
    brick = rgb(146, 76, 58)
    dark = shade(brick, 0.55)
    c.fill_rect(x - 9, base - 10, x + 9, base, brick)
    for tx in (x - 8, x + 8):
        c.fill_rect(tx - 3, base - 21, tx + 3, base, brick)
        c.fill_rect(tx - 1, base - 17, tx + 1, base - 14, INK)
    c.fill_circle(x - 8, base - 11, 2, rgb(230, 220, 184))
    c.fill_circle(x + 8, base - 11, 2, rgb(230, 220, 184))
    c.line(x - 11, base, x + 11, base, dark)


def draw_vigeland(c, x, base):
    """Vigeland Monolith: tall granite column of intertwined human figures."""
    stone = rgb(154, 154, 142)
    dark = shade(stone, 0.55)
    c.fill_rect(x - 5, base - 3, x + 5, base, stone)
    c.fill_rect(x - 2, base - 23, x + 2, base - 3, stone)
    for yy in range(base - 21, base - 5, 4):
        c.set(x - 3, yy, dark)
        c.set(x + 3, yy + 1, dark)
        c.line(x - 2, yy, x + 2, yy + 1, dark)
    c.set(x, base - 24, stone)
    c.line(x - 5, base, x + 5, base, dark)


BESPOKE = {
    CITY_ID: [
        ("oslo-opera-house", draw_opera, 20),
        ("akershus-fortress", draw_akershus, 56),
        ("royal-palace-oslo", draw_royal_palace, 94),
        ("oslo-city-hall", draw_city_hall, 128),
        ("vigeland-monolith", draw_vigeland, 162),
    ]
}
