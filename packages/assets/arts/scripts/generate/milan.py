"""Bespoke landmark portraits for Milan — registered into BESPOKE_LANDMARKS."""

from generate.landmark_kit import GOLD, INK, rgb, shade
from generate.europe_kit import fortress, stadium

CITY_ID = "milan"


def draw_duomo(c, x, base):
    """Milan Cathedral: dense white Gothic marble forest of spires and flying
    pinnacles."""
    marble = rgb(210, 198, 172)
    dark = shade(marble, 0.58)
    c.fill_rect(x - 9, base - 11, x + 9, base, marble)
    c.fill_poly([(x - 9, base - 11), (x, base - 17), (x + 9, base - 11)], marble)
    for tx, h in ((-8, 18), (-5, 21), (-2, 19), (0, 25), (2, 19), (5, 21), (8, 18)):
        c.fill_rect(x + tx - 1, base - h, x + tx + 1, base - 10, marble)
        c.fill_poly([(x + tx - 1, base - h), (x + tx, base - h - 5),
                     (x + tx + 1, base - h)], dark)
    c.fill_rect(x - 2, base - 5, x + 2, base, INK)
    c.line(x - 9, base, x + 9, base, dark)


def draw_castello(c, x, base):
    """Castello Sforzesco: broad red-brick castle walls dominated by the central
    Torre del Filarete."""
    brick = rgb(150, 74, 54)
    dark = shade(brick, 0.52)
    c.fill_rect(x - 13, base - 8, x + 13, base, brick)
    for bx in range(x - 12, x + 13, 3):
        c.set(bx, base - 9, brick)
    c.fill_rect(x - 3, base - 20, x + 3, base, brick)
    c.fill_rect(x - 1, base - 15, x + 1, base - 11, INK)
    c.fill_poly([(x - 3, base - 20), (x, base - 25), (x + 3, base - 20)], dark)
    c.line(x - 13, base, x + 13, base, dark)


def draw_san_siro(c, x, base):
    """San Siro: huge circular stadium wrapped by external spiral ramps and
    roof masts."""
    concrete = rgb(166, 166, 154)
    stadium(c, x, base, concrete, fins=False)
    dark = shade(concrete, 0.5)
    for px in (x - 12, x + 12):
        c.fill_rect(px - 1, base - 14, px + 1, base, concrete)
        c.line(px - 2, base - 13, px + 2, base - 2, dark)
    for mx in (x - 8, x + 8):
        c.line(mx, base - 10, mx, base - 17, dark)


def draw_torre_velasca(c, x, base):
    """Torre Velasca: brutalist tower with its unmistakable mushroom-like
    overhanging top."""
    concrete = rgb(160, 138, 112)
    dark = shade(concrete, 0.55)
    c.fill_rect(x - 3, base - 18, x + 3, base, concrete)
    c.fill_rect(x - 7, base - 27, x + 7, base - 18, concrete)
    for wx in range(x - 5, x + 6, 3):
        c.fill_rect(wx, base - 25, wx + 1, base - 20, INK)
    c.line(x + 7, base - 27, x + 7, base - 18, dark)
    c.line(x - 3, base, x + 3, base, dark)


def draw_galleria(c, x, base):
    """Galleria Vittorio Emanuele II: triumphal entry arch joined to a glass
    barrel-vaulted arcade."""
    stone = rgb(198, 166, 112)
    glass = rgb(92, 148, 170)
    dark = shade(stone, 0.55)
    c.fill_rect(x - 12, base - 12, x - 5, base, stone)
    c.fill_rect(x - 10, base - 7, x - 7, base, INK)
    c.set(x - 9, base - 8, INK)
    c.fill_rect(x - 4, base - 7, x + 13, base, stone)
    c.fill_ellipse(x + 4, base - 7, 8, 4, glass)
    c.line(x - 4, base - 7, x + 12, base - 7, dark)
    c.line(x - 12, base, x + 13, base, dark)


BESPOKE = {
    CITY_ID: [
        ("milan-cathedral", draw_duomo, 20),
        ("castello-sforzesco", draw_castello, 56),
        ("san-siro", draw_san_siro, 94),
        ("torre-velasca", draw_torre_velasca, 128),
        ("galleria-vittorio-emanuele-ii", draw_galleria, 162),
    ]
}
