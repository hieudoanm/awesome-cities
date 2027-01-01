"""Bespoke landmark portraits for Bratislava — registered into BESPOKE_LANDMARKS."""

from generate.landmark_kit import GOLD, INK, rgb, shade
from generate.europe_kit import cathedral, palace, tower

CITY_ID = "bratislava"


def draw_castle(c, x, base):
    """Bratislava Castle: bright rectangular hilltop block with four squat corner
    towers and red roofs."""
    hill = rgb(80, 112, 68)
    white = rgb(214, 204, 182)
    roof = rgb(146, 72, 56)
    dark = shade(white, 0.56)
    c.fill_poly([(x - 14, base), (x - 7, base - 5), (x + 7, base - 5),
                 (x + 14, base)], hill)
    c.fill_rect(x - 9, base - 13, x + 9, base - 4, white)
    for tx in (x - 8, x + 8, x - 3, x + 3):
        c.fill_rect(tx - 1, base - 17, tx + 1, base - 4, white)
        c.fill_poly([(tx - 2, base - 17), (tx, base - 21), (tx + 2, base - 17)], roof)
    c.fill_rect(x - 1, base - 9, x + 1, base - 4, INK)
    c.line(x - 9, base - 4, x + 9, base - 4, dark)


def draw_cathedral(c, x, base):
    """St Martin's Cathedral: Gothic coronation church with one tall green spire."""
    stone = rgb(178, 148, 104)
    copper = rgb(72, 124, 90)
    cathedral(c, x, base, stone, spires=0, height=14)
    c.fill_rect(x - 2, base - 23, x + 2, base - 10, stone)
    c.fill_poly([(x - 3, base - 23), (x, base - 31), (x + 3, base - 23)], copper)


def draw_michael(c, x, base):
    """Michael's Gate: pale baroque medieval gate tower with copper onion cap."""
    stone = rgb(202, 184, 146)
    copper = rgb(72, 124, 90)
    dark = shade(stone, 0.55)
    c.fill_rect(x - 4, base - 20, x + 4, base, stone)
    c.fill_rect(x - 2, base - 6, x + 2, base, INK)
    c.fill_circle(x, base - 13, 2, rgb(232, 224, 190))
    c.set(x, base - 13, INK)
    c.fill_rect(x - 3, base - 23, x + 3, base - 20, stone)
    c.fill_poly([(x - 4, base - 23), (x, base - 28), (x + 4, base - 23)], copper)
    c.line(x - 4, base, x + 4, base, dark)


def draw_ufo(c, x, base):
    """UFO Bridge: single inclined pylon crowned by the famous flying-saucer deck."""
    steel = rgb(158, 166, 166)
    dark = shade(steel, 0.55)
    c.line(x - 14, base - 5, x + 14, base - 5, steel)
    c.line(x - 2, base, x + 2, base - 24, steel)
    c.fill_ellipse(x + 2, base - 24, 6, 2, steel)
    c.line(x + 2, base - 22, x + 2, base - 27, dark)
    for cx in range(x - 10, x + 11, 5):
        c.line(x + 1, base - 21, cx, base - 5, dark)
    c.line(x - 14, base, x + 14, base, dark)


def draw_theatre(c, x, base):
    """Slovak National Theatre: pale neo-Renaissance theater facade with central
    pediment."""
    palace(c, x, base, rgb(204, 180, 132), width=28, height=8, columns=True, pediment=True)


BESPOKE = {
    CITY_ID: [
        ("bratislava-castle", draw_castle, 20),
        ("st-martin-s-cathedral-bratislava", draw_cathedral, 56),
        ("michael-s-gate", draw_michael, 94),
        ("ufo-bridge", draw_ufo, 128),
        ("slovak-national-theatre", draw_theatre, 162),
    ]
}
