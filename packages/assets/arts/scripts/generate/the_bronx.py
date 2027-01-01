"""Bespoke landmark portraits for the Bronx — registered into
BESPOKE_LANDMARKS by the loader at the end of generate_capitals.py.
"""

from generate.landmark_kit import GOLD, INK, rgb, shade

CITY_ID = "the-bronx"


def draw_yankee_stadium(c, x, base):
    """Yankee Stadium: modern baseball stadium with the signature white frieze
    tracing the upper deck and broad dark seating bowl."""
    concrete = rgb(164, 164, 154)
    dark = shade(concrete, 0.58)
    white = rgb(230, 230, 220)
    c.fill_rect(x - 14, base - 10, x + 14, base, concrete)
    c.fill_rect(x - 11, base - 11, x + 11, base - 8, INK)
    # white ornamental frieze — the crucial Yankee Stadium signature
    c.line(x - 13, base - 12, x + 13, base - 12, white)
    for fx in range(x - 12, x + 13, 3):
        c.line(fx, base - 12, fx + 1, base - 14, white)
    for fx in range(x - 12, x + 13, 4):
        c.line(fx, base - 7, fx, base - 1, dark)
    c.fill_rect(x - 2, base - 5, x + 2, base, INK)


def draw_bronx_museum(c, x, base):
    """Bronx Museum of the Arts: compact contemporary museum — folded angular
    metal-and-glass facade rather than a classical rectangular block."""
    metal = rgb(116, 126, 134)
    dark = shade(metal, 0.55)
    glass = rgb(90, 150, 176)
    c.fill_poly([(x - 12, base), (x - 10, base - 9), (x - 2, base - 12),
                 (x + 4, base - 8), (x + 10, base - 10), (x + 12, base)], metal)
    c.fill_poly([(x - 6, base), (x - 4, base - 8), (x + 3, base - 5), (x + 4, base)], glass)
    c.line(x - 10, base - 9, x - 2, base - 12, dark)
    c.line(x + 4, base - 8, x + 10, base - 10, dark)
    c.fill_rect(x - 1, base - 3, x + 2, base, INK)


def draw_high_bridge(c, x, base):
    """High Bridge: the stone aqueduct bridge — repeated tall masonry arches
    marching across the Harlem River."""
    stone = rgb(172, 146, 108)
    dark = shade(stone, 0.56)
    # deck and parapet
    c.fill_rect(x - 15, base - 12, x + 15, base - 10, stone)
    c.line(x - 15, base - 12, x + 15, base - 12, dark)
    # repeated narrow piers with semicircular arch voids between
    for px in range(x - 14, x + 15, 6):
        c.fill_rect(px, base - 10, px + 1, base, stone)
    for ax in range(x - 12, x + 13, 6):
        c.fill_rect(ax, base - 5, ax + 1, base, INK)
        c.set(ax - 1, base - 5, INK)
        c.set(ax + 2, base - 5, INK)
        c.set(ax, base - 6, INK)
        c.set(ax + 1, base - 6, INK)
    c.line(x - 15, base, x + 15, base, dark)


def draw_courthouse(c, x, base):
    """Bronx County Courthouse: monumental Beaux-Arts limestone block — broad
    staircase, colossal columns and heavy sculpted attic."""
    stone = rgb(204, 190, 158)
    dark = shade(stone, 0.62)
    for i in range(3):
        c.line(x - 13 + i, base - i, x + 13 - i, base - i, dark)
    c.fill_rect(x - 13, base - 10, x + 13, base - 3, stone)
    c.fill_rect(x - 8, base - 13, x + 8, base - 10, stone)
    c.fill_rect(x - 6, base - 10, x + 6, base - 3, INK)
    for wx in range(x - 5, x + 6, 2):
        c.line(wx, base - 10, wx, base - 3, stone)
    c.line(x - 13, base - 10, x + 13, base - 10, dark)
    c.fill_rect(x - 2, base - 6, x + 2, base - 3, INK)


def draw_kingsbridge_armory(c, x, base):
    """Kingsbridge Armory: fortress-like brick castle — huge arched drill-hall
    entrance, crenellated walls and squat corner towers."""
    brick = rgb(142, 76, 58)
    dark = shade(brick, 0.52)
    c.fill_rect(x - 13, base - 10, x + 13, base, brick)
    for bx in range(x - 12, x + 13, 3):
        c.set(bx, base - 11, brick)
    # massive central round arch void
    c.fill_rect(x - 4, base - 6, x + 4, base, INK)
    c.fill_circle(x, base - 6, 4, INK)
    c.line(x - 5, base - 6, x - 5, base, dark)
    c.line(x + 5, base - 6, x + 5, base, dark)
    # squat crenellated corner towers
    for tx in (x - 13, x + 13):
        c.fill_rect(tx - 2, base - 15, tx + 2, base, brick)
        for bx in (tx - 2, tx, tx + 2):
            c.set(bx, base - 16, brick)
        c.fill_rect(tx - 1, base - 12, tx + 1, base - 9, INK)


BESPOKE = {
    CITY_ID: [
        ("yankee-stadium", draw_yankee_stadium, 20),
        ("bronx-museum-of-the-arts", draw_bronx_museum, 56),
        ("high-bridge", draw_high_bridge, 94),
        ("bronx-county-courthouse-palace", draw_courthouse, 128),
        ("kingsbridge-armory-castle", draw_kingsbridge_armory, 162),
    ]
}
