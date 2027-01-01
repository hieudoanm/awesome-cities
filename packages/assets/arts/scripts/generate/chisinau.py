"""Bespoke landmark portraits for Chișinău — registered into BESPOKE_LANDMARKS."""

from generate.landmark_kit import GOLD, INK, paint_dome, rgb, shade
from generate.europe_kit import palace

CITY_ID = "chisinau"


def draw_nativity(c, x, base):
    """Nativity Cathedral: white neoclassical cathedral with dark central dome
    and columned portico."""
    white = rgb(216, 210, 192)
    dark = shade(white, 0.56)
    c.fill_rect(x - 8, base - 9, x + 8, base, white)
    for wx in range(x - 6, x + 7, 3):
        c.line(wx, base - 9, wx, base, dark)
    c.fill_poly([(x - 7, base - 9), (x, base - 13), (x + 7, base - 9)], white)
    c.fill_rect(x - 3, base - 16, x + 3, base - 12, white)
    paint_dome(c, x, base - 16, 4, rgb(92, 112, 104), shade(rgb(92, 112, 104), 0.55))
    c.fill_rect(x - 2, base - 5, x + 2, base, INK)


def draw_arch(c, x, base):
    """Triumphal Arch Chișinău: compact white city arch with clock bell chamber."""
    white = rgb(216, 208, 188)
    dark = shade(white, 0.55)
    c.fill_rect(x - 6, base - 13, x + 6, base - 10, white)
    c.fill_rect(x - 5, base - 10, x - 3, base, white)
    c.fill_rect(x + 3, base - 10, x + 5, base, white)
    c.fill_rect(x - 1, base - 6, x + 1, base, INK)
    c.fill_circle(x, base - 11, 1, INK)
    c.line(x - 5, base, x + 5, base, dark)


def draw_parliament(c, x, base):
    """Parliament of Moldova: restrained rectangular modern civic block with
    rhythmic vertical fins."""
    concrete = rgb(184, 180, 164)
    dark = shade(concrete, 0.55)
    c.fill_rect(x - 13, base - 9, x + 13, base, concrete)
    for fx in range(x - 11, x + 12, 3):
        c.line(fx, base - 9, fx, base, dark)
    c.fill_rect(x - 2, base - 4, x + 2, base, INK)
    c.line(x - 13, base, x + 13, base, dark)


def draw_eternitate(c, x, base):
    """Eternitate Memorial: five dark rifle-like granite pylons leaning together
    over the eternal flame."""
    granite = rgb(92, 90, 86)
    dark = shade(granite, 0.55)
    for i in range(-2, 3):
        top = base - 22 + abs(i)
        c.line(x + i * 4, base, x + i, top, granite)
    c.fill_circle(x, base - 3, 2, GOLD)
    c.line(x - 10, base, x + 10, base, dark)


def draw_stephen(c, x, base):
    """Stephen the Great Monument: bronze ruler standing atop a tall granite column."""
    stone = rgb(160, 150, 132)
    bronze = rgb(72, 88, 62)
    dark = shade(stone, 0.55)
    c.fill_rect(x - 5, base - 3, x + 5, base, stone)
    c.fill_rect(x - 2, base - 18, x + 2, base - 3, stone)
    c.fill_rect(x - 1, base - 23, x + 1, base - 18, bronze)
    c.set(x, base - 25, bronze)
    c.line(x - 1, base - 21, x - 4, base - 20, bronze)
    c.line(x + 1, base - 21, x + 4, base - 22, bronze)
    c.line(x - 5, base, x + 5, base, dark)


BESPOKE = {
    CITY_ID: [
        ("nativity-cathedral-chisinau", draw_nativity, 20),
        ("triumphal-arch-chisinau", draw_arch, 56),
        ("parliament-of-moldova", draw_parliament, 94),
        ("eternitate-memorial", draw_eternitate, 128),
        ("stephen-the-great-monument", draw_stephen, 162),
    ]
}
