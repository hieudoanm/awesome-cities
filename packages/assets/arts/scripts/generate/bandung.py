"""Bespoke landmark portraits for Bandung."""

from generate.landmark_kit import GOLD, INK, WHITE, rgb, shade
from generate.europe_kit import cathedral, mosque, palace, stadium
from generate.southeast_asia_kit import colonial_block

CITY_ID = "bandung"


def draw_gedung_sate(c, x, base):
    """Gedung Sate: white Dutch-Indies government palace crowned by the tiny
    satay-skewer ornament — a vertical pin threaded through round spheres."""
    stone = rgb(224, 218, 198)
    palace(c, x, base, stone, width=29, height=9, columns=True, pediment=False)
    c.fill_rect(x - 3, base - 13, x + 3, base - 9, stone)
    c.line(x, base - 13, x, base - 21, INK)
    for yy in (base - 15, base - 17, base - 19):
        c.fill_circle(x, yy, 1, shade(stone, 0.64))
    c.set(x, base - 22, GOLD)


def draw_bandung_cathedral(c, x, base):
    """Bandung Cathedral: pale Gothic Revival church with paired needle
    spires."""
    cathedral(c, x, base, rgb(210, 204, 184), spires=2, height=15)


def draw_grand_mosque(c, x, base):
    """Grand Mosque of Bandung: broad contemporary mosque mass with a dark
    layered roof and two exceptionally tall civic minarets."""
    mosque(c, x, base, rgb(204, 200, 178), minarets=2)
    c.line(x - 7, base - 10, x + 7, base - 10, shade(rgb(204, 200, 178), 0.45))


def draw_si_jalak_harupat(c, x, base):
    """Si Jalak Harupat Stadium: low football bowl with red accent roof line."""
    stadium(c, x, base, rgb(172, 172, 158), accent=rgb(184, 54, 48))


def draw_asia_africa_museum(c, x, base):
    """Asia Africa Conference Museum: restrained Art Deco colonial facade and
    central stepped crown."""
    colonial_block(c, x, base, rgb(218, 210, 188), width=28, height=9, tower=True)


BESPOKE = {
    CITY_ID: [
        ("gedung-sate", draw_gedung_sate, 20),
        ("bandung-cathedral", draw_bandung_cathedral, 56),
        ("grand-mosque-of-bandung", draw_grand_mosque, 94),
        ("si-jalak-harupat-stadium", draw_si_jalak_harupat, 128),
        ("asia-africa-conference-museum", draw_asia_africa_museum, 162),
    ]
}
