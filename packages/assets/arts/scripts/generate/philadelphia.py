"""Bespoke landmark portraits for Philadelphia — registered into
BESPOKE_LANDMARKS by the loader at the end of generate_capitals.py.
"""

from generate.landmark_kit import GOLD, INK, paint_dome, rgb, shade


CITY_ID = "philadelphia"


def draw_city_hall(c, x, base):
    """Philadelphia City Hall: the vast Second Empire masonry pile with a
    mansarded center and soaring clock tower carrying William Penn."""
    stone = rgb(198, 184, 158)
    dark = shade(stone, 0.66)
    roof = rgb(94, 104, 108)
    # broad ornate municipal block
    c.fill_rect(x - 13, base - 9, x + 13, base, stone)
    c.line(x - 13, base - 9, x + 13, base - 9, dark)
    for wx in range(x - 11, x + 12, 4):
        c.fill_rect(wx, base - 6, wx + 1, base - 3, INK)
    # mansard roofline and corner pavilions
    c.fill_poly([(x - 13, base - 9), (x - 9, base - 13), (x + 9, base - 13),
                 (x + 13, base - 9)], roof)
    for tx in (x - 10, x + 10):
        c.fill_rect(tx - 1, base - 15, tx + 1, base - 9, stone)
        c.fill_poly([(tx - 2, base - 15), (tx, base - 18), (tx + 2, base - 15)], roof)
    # tall central clock tower, belfry and statue finial
    c.fill_rect(x - 3, base - 29, x + 3, base - 13, stone)
    c.line(x + 3, base - 29, x + 3, base - 13, dark)
    c.fill_rect(x - 2, base - 25, x + 2, base - 21, INK)
    c.fill_rect(x - 4, base - 32, x + 4, base - 29, stone)
    c.fill_poly([(x - 3, base - 32), (x, base - 37), (x + 3, base - 32)], roof)
    c.line(x, base - 37, x, base - 41, dark)
    c.set(x, base - 42, GOLD)


def draw_independence_hall(c, x, base):
    """Independence Hall: red-brick Georgian facade, white clock tower,
    octagonal belfry and slender wooden spire."""
    brick = rgb(158, 82, 62)
    dark = shade(brick, 0.62)
    white = rgb(238, 236, 224)
    # symmetrical brick hall and hyphens
    c.fill_rect(x - 13, base - 8, x + 13, base, brick)
    c.line(x - 13, base - 8, x + 13, base - 8, dark)
    for wx in (x - 10, x - 6, x + 6, x + 10):
        c.fill_rect(wx - 1, base - 6, wx, base - 3, INK)
        c.line(wx - 1, base - 7, wx, base - 7, white)
    # central pedimented block and door
    c.fill_rect(x - 4, base - 10, x + 4, base, brick)
    c.fill_poly([(x - 4, base - 10), (x, base - 13), (x + 4, base - 10)], white)
    c.fill_rect(x - 1, base - 4, x + 1, base, INK)
    # white clock stage, darker belfry openings, cupola and spire
    c.fill_rect(x - 2, base - 20, x + 2, base - 13, white)
    c.set(x, base - 17, INK)
    c.fill_rect(x - 3, base - 24, x + 3, base - 20, white)
    for wx in (x - 2, x + 1):
        c.fill_rect(wx, base - 23, wx, base - 21, INK)
    c.fill_poly([(x - 3, base - 24), (x, base - 29), (x + 3, base - 24)], white)
    c.line(x, base - 29, x, base - 33, INK)


def draw_art_museum(c, x, base):
    """Philadelphia Museum of Art: the hilltop Greek temple — long ceremonial
    steps, columned pedimented center and low symmetrical wings."""
    stone = rgb(214, 188, 142)
    dark = shade(stone, 0.66)
    # monumental cascading steps
    for i in range(4):
        c.line(x - 15 + i, base - i, x + 15 - i, base - i, dark)
    # long temple platform and wings
    c.fill_rect(x - 14, base - 8, x + 14, base - 4, stone)
    c.line(x - 14, base - 8, x + 14, base - 8, dark)
    # central pedimented temple front
    c.fill_rect(x - 7, base - 12, x + 7, base - 4, stone)
    c.fill_poly([(x - 8, base - 12), (x, base - 17), (x + 8, base - 12)], stone)
    c.fill_rect(x - 5, base - 10, x + 5, base - 4, INK)
    for wx in range(x - 5, x + 6, 2):
        c.line(wx, base - 10, wx, base - 4, stone)
    # side colonnade hints
    for wx in (x - 12, x - 10, x + 10, x + 12):
        c.line(wx, base - 7, wx, base - 4, dark)


def draw_ben_franklin_bridge(c, x, base):
    """Benjamin Franklin Bridge: steel suspension span — two braced towers,
    dipping main cables and dense vertical suspenders over the deck."""
    steel = rgb(82, 122, 154)
    dark = shade(steel, 0.58)
    # deck
    c.line(x - 15, base - 2, x + 15, base - 2, dark)
    c.line(x - 15, base - 1, x + 15, base - 1, steel)
    # paired braced towers
    for tx in (x - 8, x + 8):
        c.line(tx - 1, base - 2, tx - 1, base - 16, steel)
        c.line(tx + 1, base - 2, tx + 1, base - 16, steel)
        for yy in (base - 6, base - 11, base - 15):
            c.line(tx - 1, yy, tx + 1, yy, steel)
    # main cables: shallow catenary between towers and steep outer anchor runs
    for i in range(17):
        t = i / 16
        xx = round(x - 8 + 16 * t)
        yy = round(base - 15 + 6 * (1 - (2 * t - 1) ** 2) * -1)
        # invert parabola: high at towers, low in the center
        yy = round(base - 9 - 6 * (2 * t - 1) ** 2)
        c.set(xx, yy, steel)
    c.line(x - 15, base - 5, x - 8, base - 15, steel)
    c.line(x + 8, base - 15, x + 15, base - 5, steel)
    # vertical suspenders in the central panel
    for sx in range(x - 6, x + 7, 3):
        c.line(sx, base - 2, sx, base - 10, dark)


def draw_cathedral_basilica(c, x, base):
    """Cathedral Basilica of Saints Peter and Paul: Italianate brownstone
    basilica with columned portico and the great central copper dome."""
    stone = rgb(174, 142, 110)
    dark = shade(stone, 0.62)
    copper = rgb(92, 142, 126)
    # broad basilica facade
    c.fill_rect(x - 11, base - 9, x + 11, base, stone)
    c.line(x - 11, base - 9, x + 11, base - 9, dark)
    # columned portico and triangular pediment
    c.fill_rect(x - 5, base - 11, x + 5, base, stone)
    c.fill_poly([(x - 6, base - 11), (x, base - 15), (x + 6, base - 11)], stone)
    for wx in range(x - 4, x + 5, 2):
        c.line(wx, base - 10, wx, base, dark)
    c.fill_rect(x - 1, base - 4, x + 1, base, INK)
    # high drum and verdigris dome behind the pediment
    c.fill_rect(x - 3, base - 18, x + 3, base - 12, stone)
    paint_dome(c, x, base - 18, 5, copper, shade(copper, 0.62))
    c.fill_rect(x - 1, base - 24, x + 1, base - 22, copper)
    c.line(x, base - 24, x, base - 27, GOLD)
    # small side urns
    for px in (x - 8, x + 8):
        c.set(px, base - 11, dark)


BESPOKE = {
    CITY_ID: [
        ("philadelphia-city-hall", draw_city_hall, 20),
        ("independence-hall-tower", draw_independence_hall, 56),
        ("philadelphia-museum-of-art", draw_art_museum, 94),
        ("ben-franklin-bridge", draw_ben_franklin_bridge, 128),
        ("cathedral-basilica-of-saints-peter-and-paul", draw_cathedral_basilica, 162),
    ]
}
