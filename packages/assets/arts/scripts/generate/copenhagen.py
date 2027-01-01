"""Bespoke landmark portraits for Copenhagen — registered into BESPOKE_LANDMARKS."""

from generate.landmark_kit import GOLD, INK, paint_dome, rgb, shade
from generate.europe_kit import palace, stadium, tower

CITY_ID = "copenhagen"


def draw_christiansborg(c, x, base):
    """Christiansborg: long granite palace with the high, steep central tower."""
    stone = rgb(154, 132, 104)
    palace(c, x, base, stone, width=27, height=8, columns=True, pediment=False)
    c.fill_rect(x - 3, base - 20, x + 3, base - 8, stone)
    c.fill_poly([(x - 3, base - 20), (x, base - 27), (x + 3, base - 20)], shade(stone, 0.5))
    c.set(x, base - 28, GOLD)


def draw_rosenberg(c, x, base):
    """Rosenborg Castle: Dutch Renaissance brick castle with stepped gables
    and clustered copper spires."""
    brick = rgb(154, 76, 58)
    copper = rgb(66, 126, 98)
    dark = shade(brick, 0.55)
    c.fill_rect(x - 9, base - 10, x + 9, base, brick)
    for gx in (-7, 0, 7):
        c.fill_poly([(x + gx - 3, base - 10), (x + gx, base - 15),
                     (x + gx + 3, base - 10)], brick)
        c.set(x + gx, base - 12, INK)
    for tx in (x - 10, x + 10):
        c.fill_rect(tx - 1, base - 16, tx + 1, base, brick)
        c.fill_poly([(tx - 2, base - 16), (tx, base - 23), (tx + 2, base - 16)], copper)
    c.fill_rect(x - 2, base - 5, x + 2, base, INK)
    c.line(x - 10, base, x + 11, base, dark)


def draw_rundetarn(c, x, base):
    """Rundetårn: broad cylindrical spiral tower topped by an observatory."""
    brick = rgb(162, 94, 66)
    dark = shade(brick, 0.55)
    c.fill_rect(x - 4, base - 22, x + 4, base, brick)
    for yy in range(base - 20, base - 2, 4):
        c.line(x - 4, yy, x + 4, yy - 1, dark)
    c.fill_rect(x - 5, base - 25, x + 5, base - 22, brick)
    c.fill_rect(x - 2, base - 24, x + 2, base - 22, INK)
    c.line(x, base - 25, x, base - 28, dark)


def draw_little_mermaid(c, x, base):
    """The Little Mermaid: tiny seated bronze figure turning on a shoreline rock."""
    bronze = rgb(74, 105, 91)
    rock = rgb(105, 112, 108)
    c.fill_poly([(x - 7, base), (x - 3, base - 4), (x + 4, base - 3),
                 (x + 8, base)], rock)
    # curled tail, torso, head, and one raised arm in a few unmistakable pixels
    c.line(x - 1, base - 4, x - 5, base - 2, bronze)
    c.line(x - 1, base - 4, x + 2, base - 7, bronze)
    c.line(x + 2, base - 7, x + 3, base - 10, bronze)
    c.set(x + 3, base - 12, bronze)
    c.line(x + 2, base - 8, x + 5, base - 9, bronze)


def draw_parken(c, x, base):
    """Parken Stadium: enclosed rectangular Danish national stadium bowl."""
    stadium(c, x, base, rgb(168, 166, 154), accent=rgb(160, 48, 52), fins=False)
    c.line(x - 13, base - 5, x + 13, base - 5, shade(rgb(168, 166, 154), 0.58))


BESPOKE = {
    CITY_ID: [
        ("christiansborg", draw_christiansborg, 20),
        ("rosenborg-castle", draw_rosenberg, 56),
        ("rundetarn", draw_rundetarn, 94),
        ("the-little-mermaid", draw_little_mermaid, 128),
        ("parken-stadium", draw_parken, 162),
    ]
}
