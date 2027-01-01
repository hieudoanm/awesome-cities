"""Bespoke landmark portraits for Ljubljana — registered into BESPOKE_LANDMARKS."""

from generate.landmark_kit import GOLD, INK, paint_dome, rgb, shade
from generate.europe_kit import bridge, cathedral, fortress, stadium

CITY_ID = "ljubljana"


def draw_castle(c, x, base):
    """Ljubljana Castle: pale fortress and lookout tower crowning the wooded hill."""
    hill = rgb(76, 110, 64)
    stone = rgb(190, 170, 130)
    dark = shade(stone, 0.55)
    c.fill_poly([(x - 14, base), (x - 7, base - 6), (x + 5, base - 8),
                 (x + 14, base)], hill)
    c.fill_rect(x - 6, base - 13, x + 6, base - 7, stone)
    c.fill_rect(x + 3, base - 19, x + 6, base - 7, stone)
    c.fill_poly([(x + 3, base - 19), (x + 4, base - 23), (x + 6, base - 19)], dark)
    c.fill_rect(x - 1, base - 11, x + 1, base - 7, INK)


def draw_triple_bridge(c, x, base):
    """Triple Bridge: three adjacent pale pedestrian spans fanning across the river."""
    stone = rgb(202, 188, 154)
    dark = shade(stone, 0.56)
    for oy in (0, 2, 4):
        c.line(x - 13, base - oy, x + 13, base - oy, stone)
        for ax in (x - 7, x, x + 7):
            c.line(ax - 2, base - oy, ax, base - oy - 2, stone)
            c.line(ax, base - oy - 2, ax + 2, base - oy, stone)
    c.line(x - 13, base, x + 13, base, dark)


def draw_dragon_bridge(c, x, base):
    """Dragon Bridge: low concrete span guarded by green bronze dragons."""
    concrete = rgb(166, 164, 146)
    bronze = rgb(62, 112, 78)
    bridge(c, x, base, concrete, arches=1)
    for dx in (x - 10, x + 10):
        c.fill_rect(dx - 1, base - 12, dx + 2, base - 7, bronze)
        c.line(dx + 2, base - 11, dx + 5, base - 13, bronze)
        c.line(dx - 1, base - 11, dx - 4, base - 12, bronze)
        c.set(dx + 4, base - 14, bronze)


def draw_cathedral(c, x, base):
    """Ljubljana Cathedral: Baroque church with green dome and twin modest towers."""
    stone = rgb(194, 164, 118)
    cathedral(c, x, base, stone, spires=2, dome=rgb(72, 124, 88), height=14)


def draw_stozice(c, x, base):
    """Stožice Stadium: compact sunken modern bowl with continuous light roof."""
    stadium(c, x, base, rgb(170, 172, 160), accent=rgb(216, 216, 204), fins=False)


BESPOKE = {
    CITY_ID: [
        ("ljubljana-castle", draw_castle, 20),
        ("triple-bridge", draw_triple_bridge, 56),
        ("dragon-bridge-ljubljana", draw_dragon_bridge, 94),
        ("ljubljana-cathedral", draw_cathedral, 128),
        ("stozice-stadium", draw_stozice, 162),
    ]
}
