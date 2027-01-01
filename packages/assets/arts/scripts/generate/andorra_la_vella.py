"""Bespoke landmark portraits for Andorra la Vella — registered into
BESPOKE_LANDMARKS."""

from generate.landmark_kit import GOLD, INK, rgb, shade
from generate.europe_kit import bridge, cathedral, stadium

CITY_ID = "andorra-la-vella"


def draw_casa_vall(c, x, base):
    """Casa de la Vall: rugged grey stone parliament house with fortified corner
    tower and small belfry."""
    stone = rgb(154, 142, 120)
    dark = shade(stone, 0.55)
    c.fill_rect(x - 9, base - 10, x + 9, base, stone)
    c.fill_rect(x + 7, base - 17, x + 11, base, stone)
    c.fill_rect(x + 8, base - 14, x + 10, base - 11, INK)
    c.fill_poly([(x + 7, base - 17), (x + 9, base - 21), (x + 11, base - 17)], dark)
    c.fill_rect(x - 2, base - 5, x + 2, base, INK)
    for bx in range(x - 8, x + 9, 3):
        c.set(bx, base - 11, stone)
    c.line(x - 9, base, x + 11, base, dark)


def draw_sant_esteve(c, x, base):
    """Sant Esteve Church: small stone parish church with Romanesque bell tower."""
    cathedral(c, x, base, rgb(168, 146, 112), spires=1, height=12)


def draw_sant_andreu(c, x, base):
    """Església de Sant Andreu: modest Pyrenean stone church with simple gable
    and bellcote."""
    stone = rgb(164, 142, 108)
    dark = shade(stone, 0.55)
    c.fill_rect(x - 8, base - 9, x + 8, base, stone)
    c.fill_poly([(x - 8, base - 9), (x, base - 14), (x + 8, base - 9)], stone)
    c.fill_rect(x - 2, base - 5, x + 2, base, INK)
    c.fill_rect(x - 1, base - 17, x + 1, base - 14, stone)
    c.fill_poly([(x - 2, base - 17), (x, base - 20), (x + 2, base - 17)], dark)
    c.line(x - 8, base, x + 8, base, dark)


def draw_national_stadium(c, x, base):
    """Andorra National Stadium: tiny mountain football ground with compact stands."""
    stadium(c, x, base, rgb(164, 166, 152), fins=True)


def draw_pont_paris(c, x, base):
    """Pont de París: modern cable-stayed bridge with single inclined white pylon."""
    white = rgb(212, 212, 202)
    dark = shade(white, 0.55)
    c.line(x - 13, base - 4, x + 13, base - 4, white)
    c.line(x - 2, base, x + 4, base - 21, white)
    for cx in range(x - 10, x + 12, 4):
        c.line(x + 3, base - 19, cx, base - 4, dark)
    c.line(x - 13, base, x + 13, base, dark)


BESPOKE = {
    CITY_ID: [
        ("casa-de-la-vall", draw_casa_vall, 20),
        ("sant-esteve-church", draw_sant_esteve, 56),
        ("esglesia-de-sant-andreu", draw_sant_andreu, 94),
        ("andorra-national-stadium", draw_national_stadium, 128),
        ("pont-de-paris", draw_pont_paris, 162),
    ]
}
