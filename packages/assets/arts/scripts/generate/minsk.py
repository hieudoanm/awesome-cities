"""Bespoke landmark portraits for Minsk — registered into BESPOKE_LANDMARKS."""

from generate.landmark_kit import GOLD, INK, paint_dome, rgb, shade
from generate.europe_kit import cathedral, orthodox, stadium

CITY_ID = "minsk"


def draw_holy_spirit(c, x, base):
    """Holy Spirit Cathedral: white Baroque Orthodox cathedral with twin green
    towers and golden crosses."""
    white = rgb(214, 208, 190)
    green = rgb(72, 126, 90)
    cathedral(c, x, base, white, spires=2, dome=green, height=15)
    # green cupped tower roofs
    for tx in (x - 10, x + 10):
        paint_dome(c, tx, base - 20, 3, green, shade(green, 0.56))


def draw_simon_helena(c, x, base):
    """Church of Saints Simon and Helena: red-brick neo-Romanesque church with
    asymmetric towers."""
    brick = rgb(150, 66, 52)
    dark = shade(brick, 0.52)
    c.fill_rect(x - 8, base - 11, x + 8, base, brick)
    c.fill_poly([(x - 8, base - 11), (x, base - 16), (x + 8, base - 11)], brick)
    for tx, h in ((x - 10, 20), (x + 10, 17)):
        c.fill_rect(tx - 2, base - h, tx + 2, base, brick)
        c.fill_poly([(tx - 2, base - h), (tx, base - h - 5), (tx + 2, base - h)], dark)
    c.fill_rect(x - 2, base - 5, x + 2, base, INK)
    c.line(x - 10, base, x + 12, base, dark)


def draw_island_tears(c, x, base):
    """Island of Tears Chapel: tiny rough-stone memorial chapel with a small
    dome and mourning angel."""
    stone = rgb(146, 132, 112)
    dark = shade(stone, 0.52)
    c.fill_rect(x - 5, base - 12, x + 5, base, stone)
    c.fill_poly([(x - 5, base - 12), (x, base - 16), (x + 5, base - 12)], stone)
    paint_dome(c, x, base - 16, 3, shade(stone, 0.8), dark)
    c.fill_rect(x - 1, base - 6, x + 1, base, INK)
    c.set(x - 7, base - 7, stone)
    c.line(x - 8, base - 6, x - 6, base - 4, stone)


def draw_minsk_arena(c, x, base):
    """Minsk-Arena: smooth glass-and-concrete indoor arena disc."""
    glass = rgb(92, 144, 168)
    concrete = rgb(170, 170, 158)
    dark = shade(glass, 0.55)
    c.fill_ellipse(x, base - 5, 13, 5, concrete)
    c.fill_ellipse(x, base - 7, 10, 4, glass)
    c.line(x - 10, base - 7, x + 10, base - 7, dark)
    c.fill_rect(x - 2, base - 3, x + 2, base, INK)


def draw_library(c, x, base):
    """National Library of Belarus: faceted diamond-like glass rhombicuboctahedron
    raised on a low podium."""
    glass = rgb(70, 130, 156)
    dark = shade(glass, 0.48)
    c.fill_rect(x - 8, base - 5, x + 8, base, rgb(150, 154, 148))
    c.fill_poly([(x, base - 29), (x + 9, base - 21), (x + 9, base - 11),
                 (x, base - 5), (x - 9, base - 11), (x - 9, base - 21)], glass)
    c.line(x, base - 29, x, base - 5, dark)
    c.line(x - 9, base - 21, x + 9, base - 21, dark)
    c.line(x - 9, base - 11, x + 9, base - 11, dark)


BESPOKE = {
    CITY_ID: [
        ("holy-spirit-cathedral-minsk", draw_holy_spirit, 20),
        ("church-of-saints-simon-and-helena", draw_simon_helena, 56),
        ("island-of-tears-chapel", draw_island_tears, 94),
        ("minsk-arena", draw_minsk_arena, 128),
        ("national-library-of-belarus", draw_library, 162),
    ]
}
