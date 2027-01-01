"""Bespoke landmark portraits for Saint Petersburg — registered into
BESPOKE_LANDMARKS."""

from generate.landmark_kit import GOLD, INK, paint_dome, paint_onion, rgb, shade
from generate.europe_kit import palace, stadium

CITY_ID = "saint-petersburg"


def draw_isaacs(c, x, base):
    """Saint Isaac's Cathedral: huge grey granite classical mass crowned by a
    gilded central dome."""
    stone = rgb(162, 152, 132)
    dark = shade(stone, 0.55)
    c.fill_rect(x - 10, base - 10, x + 10, base, stone)
    for wx in range(x - 8, x + 9, 3):
        c.line(wx, base - 9, wx, base - 1, dark)
    c.fill_rect(x - 4, base - 16, x + 4, base - 10, stone)
    paint_dome(c, x, base - 16, 6, GOLD, shade(GOLD, 0.66))
    c.line(x, base - 23, x, base - 26, GOLD)
    c.line(x - 10, base, x + 10, base, dark)


def draw_savior_blood(c, x, base):
    """Church of the Savior on Blood: highly ornamental Russian revival church
    with many colored onion domes."""
    stone = rgb(176, 96, 68)
    colors = [GOLD, rgb(72, 136, 150), rgb(124, 78, 148), rgb(76, 150, 92)]
    dark = shade(stone, 0.55)
    c.fill_rect(x - 8, base - 11, x + 8, base, stone)
    for i, (ox, col) in enumerate(zip((-6, -2, 3, 7), colors)):
        c.fill_rect(x + ox - 1, base - 15 - (i % 2), x + ox + 1, base - 11, stone)
        paint_onion(c, x + ox, base - 14 - (i % 2), 2, col)
    c.fill_rect(x - 2, base - 5, x + 2, base, INK)
    c.line(x - 8, base, x + 8, base, dark)


def draw_peter_paul(c, x, base):
    """Peter and Paul Fortress: bastioned walls and the cathedral's impossibly
    slender gilded spire."""
    stone = rgb(190, 166, 118)
    dark = shade(stone, 0.55)
    c.fill_rect(x - 11, base - 7, x + 11, base, stone)
    for bx in range(x - 10, x + 11, 3):
        c.set(bx, base - 8, stone)
    c.fill_rect(x - 2, base - 18, x + 2, base - 7, stone)
    c.fill_poly([(x - 2, base - 18), (x, base - 32), (x + 2, base - 18)], GOLD)
    c.line(x, base - 32, x, base - 35, GOLD)
    c.line(x - 11, base, x + 11, base, dark)


def draw_winter(c, x, base):
    """Winter Palace: endless green-and-white Baroque facade with dense window bays."""
    green = rgb(78, 132, 108)
    white = rgb(222, 218, 198)
    dark = shade(green, 0.55)
    c.fill_rect(x - 14, base - 9, x + 14, base, green)
    for wx in range(x - 12, x + 13, 4):
        c.fill_rect(wx, base - 7, wx + 1, base - 3, white)
    c.fill_rect(x - 2, base - 5, x + 2, base, INK)
    c.line(x - 14, base - 9, x + 14, base - 9, dark)
    c.line(x - 14, base, x + 14, base, dark)


def draw_gazprom(c, x, base):
    """Gazprom Arena: futuristic silver spaceship-like bowl on a raised podium."""
    shell = rgb(190, 198, 198)
    dark = shade(shell, 0.55)
    c.fill_ellipse(x, base - 6, 14, 6, shell)
    c.line(x - 13, base - 6, x + 13, base - 6, dark)
    for px in range(x - 9, x + 10, 6):
        c.line(px, base - 2, px, base, dark)
    c.fill_rect(x - 2, base - 3, x + 2, base, INK)


BESPOKE = {
    CITY_ID: [
        ("saint-isaac-s-cathedral", draw_isaacs, 20),
        ("church-of-the-savior-on-blood", draw_savior_blood, 56),
        ("peter-and-paul-fortress", draw_peter_paul, 94),
        ("winter-palace", draw_winter, 128),
        ("gazprom-arena", draw_gazprom, 162),
    ]
}
