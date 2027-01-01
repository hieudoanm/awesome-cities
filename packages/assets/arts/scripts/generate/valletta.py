"""Bespoke landmark portraits for Valletta — registered into BESPOKE_LANDMARKS."""

from generate.landmark_kit import GOLD, INK, rgb, shade
from generate.europe_kit import cathedral, fortress, palace, stadium

CITY_ID = "valletta"


def draw_co_cathedral(c, x, base):
    """St John's Co-Cathedral: severe limestone facade with twin square bell towers."""
    stone = rgb(204, 178, 126)
    cathedral(c, x, base, stone, spires=2, height=14)
    for tx in (x - 10, x + 10):
        c.fill_rect(tx - 1, base - 17, tx + 1, base - 13, INK)


def draw_grandmaster(c, x, base):
    """Grandmaster's Palace: long austere palace front with deep repeated windows."""
    palace(c, x, base, rgb(198, 170, 118), width=28, height=9, columns=False, pediment=False)
    for wx in range(x - 11, x + 12, 4):
        c.fill_rect(wx, base - 7, wx + 1, base - 3, INK)


def draw_fort_elmo(c, x, base):
    """Fort Saint Elmo: angular star-fort bastions reaching into the harbor."""
    stone = rgb(176, 150, 104)
    dark = shade(stone, 0.55)
    c.fill_poly([(x - 14, base), (x - 9, base - 8), (x, base - 5),
                 (x + 9, base - 8), (x + 14, base)], stone)
    c.fill_poly([(x - 9, base - 8), (x, base - 12), (x + 9, base - 8),
                 (x, base - 5)], stone)
    c.fill_rect(x - 2, base - 7, x + 2, base - 4, INK)
    c.line(x - 14, base, x + 14, base, dark)


def draw_manoel(c, x, base):
    """Manoel Theatre: small Baroque theater facade with central pediment."""
    palace(c, x, base, rgb(202, 176, 128), width=23, height=8, columns=True, pediment=True)


def draw_ta_qali(c, x, base):
    """National Stadium Ta' Qali: low open Maltese national football bowl."""
    stadium(c, x, base, rgb(172, 166, 148), fins=True)


BESPOKE = {
    CITY_ID: [
        ("st-john-s-co-cathedral", draw_co_cathedral, 20),
        ("grandmaster-s-palace-valletta", draw_grandmaster, 56),
        ("fort-saint-elmo", draw_fort_elmo, 94),
        ("manoel-theatre", draw_manoel, 128),
        ("national-stadium-ta-qali", draw_ta_qali, 162),
    ]
}
