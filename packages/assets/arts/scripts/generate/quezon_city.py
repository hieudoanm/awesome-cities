"""Bespoke landmark portraits for Quezon City."""

from generate.landmark_kit import GOLD, INK, rgb, shade
from generate.europe_kit import modern_tower, stadium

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


def draw_santo_domingo(c, x, base):
    """Santo Domingo Church, Quezon City: Jose Maria Zaragoza's art-deco
    mission-modern basilica — receding planes, triple portals, squat tower,
    huge relief frieze."""
    concrete = rgb(218, 204, 178)
    dark = rgb(168, 154, 130)
    glass = rgb(72, 104, 134)
    # broad stepped art-deco facade, receding toward the center
    c.fill_rect(x - 9, base - 5, x + 9, base, concrete)
    c.fill_rect(x - 7, base - 8, x + 7, base - 5, concrete)
    c.fill_rect(x - 4, base - 11, x + 4, base - 8, concrete)
    for sx in (-8, -6, 6, 8):
        c.line(x + sx, base - 5, x + sx, base, dark)
    # triple portals and the high relief band above them
    for px in (x - 5, x, x + 5):
        c.fill_rect(px - 1, base - 3, px, base, INK)
    c.line(x - 6, base - 5, x + 6, base - 5, gold := rgb(188, 142, 66))
    c.fill_rect(x - 2, base - 7, x + 2, base - 6, gold)
    # squat side tower and simple cross
    tx = x + 10
    c.fill_rect(tx - 1, base - 12, tx + 1, base, concrete)
    c.fill_rect(tx, base - 8, tx, base - 6, glass)
    c.line(tx, base - 12, tx, base - 15, GOLD)
    c.line(tx - 1, base - 14, tx + 1, base - 14, GOLD)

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
        ("santo-domingo-church-quezon-city", draw_santo_domingo, 94),
        ("quezon-city-hall", draw_city_hall, 128),
        ("ninoy-aquino-stadium", draw_ninoy_aquino, 162),
    ]
}
