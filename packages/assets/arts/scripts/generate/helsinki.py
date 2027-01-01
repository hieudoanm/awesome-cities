"""Bespoke landmark portraits for Helsinki — registered into BESPOKE_LANDMARKS."""

from generate.landmark_kit import GOLD, INK, paint_dome, rgb, shade
from generate.europe_kit import cathedral, orthodox, stadium

CITY_ID = "helsinki"


def draw_helsinki_cathedral(c, x, base):
    """Helsinki Cathedral: white neoclassical stair-fronted church crowned by
    green domes."""
    white = rgb(226, 224, 208)
    green = rgb(66, 128, 92)
    cathedral(c, x, base, white, spires=0, dome=green, height=15)
    # broad steps and four small corner domes
    for i in range(4):
        c.line(x - 11 + i, base - i, x + 11 - i, base - i, shade(white, 0.72))
    for ox in (-6, 6):
        paint_dome(c, x + ox, base - 13, 2, green, shade(green, 0.6))


def draw_uspenski(c, x, base):
    """Uspenski Cathedral: red-brick Orthodox cathedral with golden onion domes."""
    brick = rgb(156, 70, 52)
    orthodox(c, x, base, brick, GOLD, domes=4)
    for tx in (x - 8, x + 8):
        c.fill_rect(tx - 1, base - 16, tx + 1, base, brick)


def draw_temppeliaukio(c, x, base):
    """Temppeliaukio Church: the rock church — a low copper disc sunk into
    rugged stone."""
    rock = rgb(112, 104, 88)
    copper = rgb(148, 92, 54)
    c.fill_poly([(x - 13, base), (x - 8, base - 6), (x, base - 8),
                 (x + 9, base - 5), (x + 13, base)], rock)
    c.fill_ellipse(x, base - 7, 8, 3, copper)
    c.line(x - 7, base - 7, x + 7, base - 7, shade(copper, 0.55))


def draw_olympic_stadium(c, x, base):
    """Helsinki Olympic Stadium: low white bowl beside its slender tower."""
    concrete = rgb(205, 204, 190)
    stadium(c, x - 2, base, concrete, fins=False)
    c.fill_rect(x + 11, base - 27, x + 13, base, concrete)
    c.fill_rect(x + 11, base - 23, x + 13, base - 20, INK)
    c.line(x + 12, base - 27, x + 12, base - 30, shade(concrete, 0.55))


def draw_sibelius(c, x, base):
    """Sibelius Monument: a floating cluster of vertical steel organ pipes."""
    steel = rgb(150, 164, 166)
    dark = shade(steel, 0.55)
    heights = (13, 18, 22, 16, 20, 14, 17)
    for i, h in enumerate(heights):
        px = x - 9 + i * 3
        c.fill_rect(px, base - h, px + 1, base - 3, steel)
        c.line(px + 1, base - h, px + 1, base - 3, dark)
    c.line(x - 10, base, x + 10, base, dark)


BESPOKE = {
    CITY_ID: [
        ("helsinki-cathedral", draw_helsinki_cathedral, 20),
        ("uspenski-cathedral", draw_uspenski, 56),
        ("temppeliaukio-church", draw_temppeliaukio, 94),
        ("helsinki-olympic-stadium", draw_olympic_stadium, 128),
        ("sibelius-monument", draw_sibelius, 162),
    ]
}
