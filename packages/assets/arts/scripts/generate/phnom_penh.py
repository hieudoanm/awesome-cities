"""Bespoke landmark portraits for Phnom Penh."""

from generate.landmark_kit import GOLD, INK, rgb, shade
from generate.europe_kit import stadium
from generate.southeast_asia_kit import tiered_roof, tiered_temple

CITY_ID = "phnom-penh"


def draw_royal_palace(c, x, base):
    """Royal Palace Phnom Penh: golden walls under tall green Khmer roofs and
    the central spired throne hall."""
    wall = rgb(210, 164, 70)
    roof = rgb(54, 126, 88)
    c.fill_rect(x - 12, base - 7, x + 12, base, wall)
    tiered_roof(c, x, base - 7, 11, roof)
    c.fill_rect(x - 4, base - 14, x + 4, base - 10, wall)
    tiered_roof(c, x, base - 14, 6, roof)
    tiered_roof(c, x, base - 18, 4, roof)
    c.line(x, base - 18, x, base - 24, GOLD)
    c.fill_rect(x - 2, base - 4, x + 2, base, INK)
    c.line(x - 12, base, x + 12, base, shade(wall, 0.55))


def draw_wat_phnom(c, x, base):
    """Wat Phnom: hilltop temple rising over a stepped green mound."""
    earth = rgb(78, 126, 72)
    c.fill_poly([(x - 13, base), (x - 9, base - 5), (x + 9, base - 5), (x + 13, base)], earth)
    tiered_temple(c, x, base - 5, rgb(214, 174, 92), rgb(160, 65, 48), tiers=3)


def draw_independence_monument(c, x, base):
    """Independence Monument: a terracotta lotus-shaped tower made of stacked
    narrowing Khmer tiers."""
    stone = rgb(178, 92, 58)
    dark = shade(stone, 0.52)
    c.fill_rect(x - 5, base - 3, x + 5, base, stone)
    widths = (5, 4, 3, 2)
    y = base - 3
    for i, hw in enumerate(widths):
        c.fill_rect(x - hw, y - 4, x + hw, y, stone)
        tiered_roof(c, x, y - 4, hw + 2, stone, dark)
        y -= 5
    c.fill_poly([(x - 2, y + 1), (x, y - 4), (x + 2, y + 1)], stone)
    c.line(x, y - 4, x, y - 7, dark)
    c.line(x - 5, base, x + 5, base, dark)


def draw_silver_pagoda(c, x, base):
    """Silver Pagoda: steeply tiered green-and-orange Khmer temple roof with
    golden finial above the palace compound."""
    tiered_temple(c, x, base, rgb(226, 192, 106), rgb(52, 126, 84), tiers=4)
    c.line(x - 11, base, x + 11, base, GOLD)


def draw_olympic_stadium(c, x, base):
    """Olympic Stadium Phnom Penh: broad open concrete bowl with exposed
    vertical structural fins."""
    stadium(c, x, base, rgb(178, 170, 150), fins=True)


BESPOKE = {
    CITY_ID: [
        ("royal-palace-phnom-penh", draw_royal_palace, 20),
        ("wat-phnom", draw_wat_phnom, 56),
        ("independence-monument-phnom-penh", draw_independence_monument, 94),
        ("silver-pagoda", draw_silver_pagoda, 128),
        ("olympic-stadium-phnom-penh", draw_olympic_stadium, 162),
    ]
}
