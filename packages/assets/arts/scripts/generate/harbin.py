"""Bespoke landmark portraits for harbin — registered into
BESPOKE_LANDMARKS by the loader at the end of generate_capitals.py.
"""

from _ealib import (
    GOLD,
    IMPERIAL_YELLOW,
    INK,
    RED_WALL,
    grand_theatre,
    monument_column,
    rgb,
    stadium_bowl,
    temple_hall,
)


def draw_saint_sophia_cathedral_harbin(c, x, base):
    """Saint Sophia Cathedral Harbin: the russian orthodox brick basilica — red
    brick mass, great green onion dome with cross, four satellite domes."""
    brick = rgb(160, 84, 60)
    onion = rgb(60, 130, 90)
    c.fill_rect(x - 7, base - 6, x + 7, base, brick)
    c.fill_rect(x - 1, base - 3, x + 1, base, INK)
    for wx in range(x - 5, x + 6, 3):
        c.fill_rect(wx, base - 5, wx + 1, base - 3, INK)
        c.set(wx, base - 6, INK)
    # central onion dome on tall drum
    c.fill_rect(x - 1, base - 9, x + 1, base - 6, brick)
    c.fill_circle(x, base - 11, 2, onion)
    c.set(x, base - 13, onion)
    c.line(x, base - 14, x, base - 16, GOLD)
    c.set(x, base - 15, GOLD)
    # satellite cupolas
    for dx in (-5, 5):
        c.fill_rect(x + dx, base - 8, x + dx + 1, base - 6, brick)
        c.fill_circle(x + dx, base - 9, 1, onion)
        c.set(x + dx, base - 11, GOLD)


def draw_harbin_flood_control_monument(c, x, base):
    """Harbin Flood Control Monument: memorial column on a stepped plinth."""
    monument_column(c, x, base, 12)


def draw_harbin_ice_lantern_pavilion(c, x, base):
    """Harbin Ice Lantern Pavilion: open pavilion form — compact columned hall
    under a tiled hip roof."""
    temple_hall(c, x, base, 7, RED_WALL, IMPERIAL_YELLOW, roof_rise=2)


def draw_harbin_grand_theatre(c, x, base):
    """Harbin Grand Theatre: grand theatre — sweeping curved shell form."""
    grand_theatre(c, x, base, 18)


def draw_harbin_international_stadium(c, x, base):
    """Harbin International Stadium: modern stadium ring — concrete tiers, roof
    shell, floodlight pylons."""
    stadium_bowl(c, x, base, 26, "full")


BESPOKE = {
    "harbin": [
        ("saint-sophia-cathedral-harbin", draw_saint_sophia_cathedral_harbin, 20),
        ("harbin-flood-control-monument", draw_harbin_flood_control_monument, 56),
        ("harbin-ice-lantern-pavilion", draw_harbin_ice_lantern_pavilion, 94),
        ("harbin-grand-theatre", draw_harbin_grand_theatre, 130),
        ("harbin-international-stadium", draw_harbin_international_stadium, 162),
    ]
}
