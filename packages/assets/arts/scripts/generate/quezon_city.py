"""Bespoke landmark portraits for Quezon City."""

from generate.landmark_kit import GOLD, INK, rgb, shade
from generate.europe_kit import modern_tower, stadium
from generate.manila import draw_manila_cathedral

CITY_ID = "quezon-city"


def draw_quezon_memorial(c, x, base):
    """Quezon Memorial Shrine: three tall Art Deco pylons over circular base."""
    stone = rgb(204, 198, 178)
    c.fill_ellipse(x, base - 1, 8, 3, stone)
    for ox in (-4, 0, 4):
        c.fill_poly([(x + ox - 1, base - 3), (x + ox, base - 25), (x + ox + 1, base - 3)], stone)
    c.line(x, base - 25, x, base - 28, GOLD)
    c.line(x - 8, base, x + 8, base, shade(stone, 0.55))


def draw_araneta(c, x, base):
    """Smart Araneta Coliseum: huge round-domed arena drum."""
    concrete = rgb(176, 176, 164)
    c.fill_rect(x - 13, base - 10, x + 13, base, concrete)
    c.fill_ellipse(x, base - 10, 12, 5, shade(concrete, 0.82))
    for wx in range(x - 10, x + 11, 5):
        c.fill_rect(wx, base - 6, wx + 2, base - 2, INK)
    c.line(x - 13, base, x + 13, base, shade(concrete, 0.55))


def draw_city_hall(c, x, base):
    """Quezon City Hall: modern civic tower above a low podium."""
    c.fill_rect(x - 11, base - 7, x + 11, base, rgb(180, 178, 160))
    modern_tower(c, x, base - 7, rgb(96, 142, 160), width=9, height=18)


def draw_ninoy_aquino(c, x, base):
    """Ninoy Aquino Stadium: low rectangular indoor arena."""
    stadium(c, x, base, rgb(172, 170, 152), fins=False)


BESPOKE = {
    CITY_ID: [
        ("quezon-memorial-shrine", draw_quezon_memorial, 20),
        ("smart-araneta-coliseum", draw_araneta, 56),
        ("manila-cathedral", draw_manila_cathedral, 94),
        ("quezon-city-hall", draw_city_hall, 128),
        ("ninoy-aquino-stadium", draw_ninoy_aquino, 162),
    ]
}
