"""Bespoke landmark portraits for Brooklyn — registered into
BESPOKE_LANDMARKS by the loader at the end of generate_capitals.py.
"""

from generate.landmark_kit import GOLD, INK, rgb, shade

CITY_ID = "brooklyn"


def suspension(c, x, base, tower_x, tower_h, color, gothic=False):
    dark = shade(color, 0.55)
    c.line(x - 15, base - 2, x + 15, base - 2, dark)
    for tx in tower_x:
        c.line(tx - 1, base - 2, tx - 1, base - tower_h, color)
        c.line(tx + 1, base - 2, tx + 1, base - tower_h, color)
        c.line(tx - 2, base - tower_h, tx + 2, base - tower_h, color)
        if gothic:
            c.fill_rect(tx - 1, base - tower_h + 3, tx + 1, base - tower_h + 9, INK)
            c.set(tx, base - tower_h + 2, INK)
            c.fill_poly([(tx - 2, base - tower_h), (tx, base - tower_h - 4),
                         (tx + 2, base - tower_h)], color)
    left, right = min(tower_x), max(tower_x)
    for i in range(right - left + 1):
        t = i / max(1, right - left)
        xx = left + i
        yy = round(base - tower_h + 2 + (tower_h - 7) * (2 * t - 1) ** 2)
        c.set(xx, yy, color)
        if xx % 3 == 0:
            c.line(xx, yy, xx, base - 2, dark)
    c.line(x - 15, base - 5, left, base - tower_h + 2, color)
    c.line(right, base - tower_h + 2, x + 15, base - 5, color)


def draw_brooklyn_bridge(c, x, base):
    """Brooklyn Bridge: stone Gothic pointed-arch towers and the fan of
    suspension cables over the elevated roadway."""
    suspension(c, x, base, (x - 8, x + 8), 18, rgb(168, 140, 104), True)


def draw_brooklyn_museum(c, x, base):
    """Brooklyn Museum: broad Beaux-Arts limestone facade — columned central
    pavilion, wide entrance stairs and low symmetrical wings."""
    stone = rgb(210, 198, 172)
    dark = shade(stone, 0.64)
    for i in range(3):
        c.line(x - 14 + i, base - i, x + 14 - i, base - i, dark)
    c.fill_rect(x - 14, base - 8, x + 14, base - 3, stone)
    c.fill_rect(x - 6, base - 11, x + 6, base - 3, stone)
    c.fill_poly([(x - 7, base - 11), (x, base - 15), (x + 7, base - 11)], stone)
    for wx in range(x - 5, x + 6, 2):
        c.line(wx, base - 10, wx, base - 3, INK)
    c.fill_rect(x - 1, base - 6, x + 1, base - 3, INK)


def draw_williamsburg_bridge(c, x, base):
    """Williamsburg Bridge: industrial steel suspension span with lattice
    towers and a heavy trussed roadway."""
    steel = rgb(92, 112, 126)
    dark = shade(steel, 0.52)
    suspension(c, x, base, (x - 8, x + 8), 15, steel)
    # dense truss diagonals along the deck distinguish it from Brooklyn Bridge
    for xx in range(x - 14, x + 14, 4):
        c.line(xx, base - 2, xx + 4, base - 5, dark)
        c.line(xx + 4, base - 2, xx, base - 5, dark)


def draw_manhattan_bridge(c, x, base):
    """Manhattan Bridge: blue-grey steel suspension bridge with open portal
    towers and a stiffened lower truss."""
    steel = rgb(76, 128, 154)
    dark = shade(steel, 0.52)
    suspension(c, x, base, (x - 7, x + 7), 17, steel)
    for tx in (x - 7, x + 7):
        # rectangular portal voids in each tower
        c.fill_rect(tx - 1, base - 12, tx + 1, base - 6, INK)
    c.line(x - 15, base - 4, x + 15, base - 4, dark)


def draw_greenpoint_church(c, x, base):
    """Greenpoint church: Brooklyn brick neo-Gothic parish church — central
    gable, pointed windows and a single tall tower with spire."""
    brick = rgb(150, 82, 62)
    dark = shade(brick, 0.55)
    c.fill_rect(x - 9, base - 10, x + 9, base, brick)
    c.fill_poly([(x - 9, base - 10), (x, base - 16), (x + 9, base - 10)], brick)
    c.fill_rect(x - 2, base - 5, x + 2, base, INK)
    c.set(x, base - 6, INK)
    # tall asymmetric tower and needle spire
    c.fill_rect(x + 7, base - 20, x + 11, base, brick)
    c.fill_rect(x + 8, base - 15, x + 10, base - 11, INK)
    c.fill_poly([(x + 7, base - 20), (x + 9, base - 29), (x + 11, base - 20)], dark)
    c.line(x + 9, base - 29, x + 9, base - 31, GOLD)


BESPOKE = {
    CITY_ID: [
        ("brooklyn-bridge", draw_brooklyn_bridge, 20),
        ("brooklyn-museum", draw_brooklyn_museum, 56),
        ("williamsburg-bridge", draw_williamsburg_bridge, 94),
        ("manhattan-bridge", draw_manhattan_bridge, 128),
        ("greenpoint-church", draw_greenpoint_church, 162),
    ]
}
