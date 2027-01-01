"""Bespoke landmark portraits for Queens — registered into
BESPOKE_LANDMARKS by the loader at the end of generate_capitals.py.
"""

from generate.landmark_kit import GOLD, INK, rgb, shade

CITY_ID = "queens"


def draw_queensboro_bridge(c, x, base):
    """Queensboro Bridge: steel cantilever bridge — heavy riveted truss spans,
    repeating X-bracing and no suspension cables."""
    steel = rgb(94, 104, 112)
    dark = shade(steel, 0.52)
    c.line(x - 15, base - 3, x + 15, base - 3, steel)
    c.line(x - 15, base - 1, x + 15, base - 1, dark)
    # repeated triangular cantilever trusses above the roadway
    for xx in range(x - 14, x + 14, 4):
        c.line(xx, base - 3, xx + 2, base - 11, steel)
        c.line(xx + 2, base - 11, xx + 4, base - 3, steel)
        c.line(xx, base - 6, xx + 4, base - 6, dark)
    # squat tower-like vertical compression posts
    for tx in (x - 8, x, x + 8):
        c.line(tx, base - 3, tx, base - 13, dark)
        c.line(tx - 1, base - 13, tx + 1, base - 13, steel)


def draw_queens_museum(c, x, base):
    """Queens Museum: the low modernist World's Fair pavilion — glass hall,
    flat roof plane and broad civic forecourt."""
    glass = rgb(100, 154, 178)
    concrete = rgb(184, 180, 166)
    dark = shade(concrete, 0.60)
    c.fill_rect(x - 13, base - 8, x + 13, base, glass)
    c.fill_rect(x - 15, base - 10, x + 15, base - 8, concrete)
    for wx in range(x - 11, x + 12, 4):
        c.line(wx, base - 7, wx, base - 1, dark)
    c.fill_rect(x - 2, base - 4, x + 2, base, INK)
    c.line(x - 14, base, x + 14, base, dark)


def draw_triborough_bridge(c, x, base):
    """Triborough/RFK Bridge: long suspension span with tall clean steel
    towers, dipping cables and vertical suspenders."""
    steel = rgb(82, 132, 158)
    dark = shade(steel, 0.55)
    c.line(x - 15, base - 2, x + 15, base - 2, dark)
    for tx in (x - 8, x + 8):
        c.line(tx - 1, base - 2, tx - 1, base - 18, steel)
        c.line(tx + 1, base - 2, tx + 1, base - 18, steel)
        c.line(tx - 2, base - 18, tx + 2, base - 18, steel)
        c.line(tx - 1, base - 10, tx + 1, base - 10, steel)
    for i in range(17):
        t = i / 16
        xx = x - 8 + i
        yy = round(base - 16 + 7 * (2 * t - 1) ** 2)
        c.set(xx, yy, steel)
        if i % 2 == 0:
            c.line(xx, yy, xx, base - 2, dark)
    c.line(x - 15, base - 5, x - 8, base - 16, steel)
    c.line(x + 8, base - 16, x + 15, base - 5, steel)


def draw_flushing_meadows_stadium(c, x, base):
    """Flushing Meadows stadium: circular open-air bowl, dark upper void and
    simple cantilevered light/canopy ring."""
    concrete = rgb(170, 168, 156)
    dark = shade(concrete, 0.60)
    c.fill_rect(x - 14, base - 9, x + 14, base, concrete)
    c.fill_rect(x - 11, base - 10, x + 11, base - 7, INK)
    c.line(x - 13, base - 11, x + 13, base - 11, dark)
    for fx in range(x - 12, x + 13, 4):
        c.line(fx, base - 6, fx, base - 1, dark)
    for fx in (x - 11, x + 11):
        c.line(fx, base - 10, fx, base - 15, dark)
        c.line(fx - 1, base - 16, fx + 1, base - 16, GOLD)


def draw_queens_borough_hall(c, x, base):
    """Queens Borough Hall: restrained neoclassical municipal block — stone
    facade, central columned portico and low hipped roof."""
    stone = rgb(206, 190, 158)
    dark = shade(stone, 0.62)
    c.fill_rect(x - 13, base - 9, x + 13, base, stone)
    c.fill_poly([(x - 13, base - 9), (x - 9, base - 12), (x + 9, base - 12),
                 (x + 13, base - 9)], dark)
    c.fill_rect(x - 5, base - 11, x + 5, base, stone)
    c.fill_poly([(x - 6, base - 11), (x, base - 15), (x + 6, base - 11)], stone)
    for wx in range(x - 4, x + 5, 2):
        c.line(wx, base - 10, wx, base, dark)
    for wx in (x - 10, x + 9):
        c.fill_rect(wx, base - 6, wx + 1, base - 3, INK)


BESPOKE = {
    CITY_ID: [
        ("queensboro-bridge", draw_queensboro_bridge, 20),
        ("queens-museum", draw_queens_museum, 56),
        ("triborough-bridge", draw_triborough_bridge, 94),
        ("flushing-meadows-stadium", draw_flushing_meadows_stadium, 128),
        ("queens-borough-hall", draw_queens_borough_hall, 162),
    ]
}
