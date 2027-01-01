"""Bespoke landmark portraits for Stockholm — registered into
BESPOKE_LANDMARKS by the loader at the end of generate_capitals.py. One file
per city so parallel authoring never contends over the monolith.
"""

from generate_capitals import GOLD, INK, rgb


CITY_ID = "stockholm"


def draw_stockholm_city_hall(c, x, base):
    """Stockholm City Hall: the waterfront brick landmark — long arcaded hall
    beside a tall square tower with open belfry stages and the dark crown-like
    lantern carrying the Three Crowns."""
    brick = rgb(164, 82, 54)
    dark = rgb(104, 52, 38)
    roof = rgb(58, 88, 76)
    water = rgb(48, 100, 132)
    # waterline and low waterside terrace
    c.fill_rect(x - 16, base - 1, x + 16, base, water)
    c.line(x - 15, base - 1, x + 15, base - 1, rgb(94, 150, 174))
    c.fill_rect(x - 14, base - 3, x + 12, base, brick)
    # long horizontal hall with repeated arches
    c.fill_rect(x - 14, base - 11, x + 4, base - 3, brick)
    c.fill_poly([(x - 14, base - 11), (x - 5, base - 15), (x + 4, base - 11)], roof)
    for ax in range(x - 12, x + 3, 4):
        c.fill_rect(ax, base - 8, ax + 1, base - 4, INK)
        c.set(ax, base - 9, INK)
    # tall square tower at right
    c.fill_rect(x + 5, base - 35, x + 13, base - 3, brick)
    c.line(x + 5, base - 35, x + 5, base - 3, dark)
    c.line(x + 13, base - 35, x + 13, base - 3, dark)
    # brick courses and narrow slit windows
    for yy in range(base - 31, base - 5, 5):
        c.line(x + 6, yy, x + 12, yy, dark)
    for yy in (base - 25, base - 16):
        c.fill_rect(x + 8, yy, x + 10, yy + 3, INK)
    # open twin belfry arches near the top
    c.fill_rect(x + 7, base - 34, x + 11, base - 29, INK)
    c.fill_rect(x + 9, base - 34, x + 9, base - 29, brick)
    # dark open lantern and tiny three-crown glint
    c.fill_rect(x + 4, base - 38, x + 14, base - 35, roof)
    c.fill_poly([(x + 5, base - 38), (x + 9, base - 44), (x + 13, base - 38)], roof)
    c.line(x + 9, base - 44, x + 9, base - 46, GOLD)
    c.set(x + 7, base - 45, GOLD)
    c.set(x + 11, base - 45, GOLD)


def draw_royal_palace_stockholm(c, x, base):
    """Royal Palace Stockholm: the immense baroque palace — wide, severe and
    symmetrical, four storeys of ordered windows, projecting central and end
    pavilions, and a shallow roofline broken by small pediments."""
    stone = rgb(202, 174, 132)
    dark = rgb(140, 112, 78)
    roof = rgb(94, 92, 84)
    width = 35
    x0 = x - width // 2
    # massive rectangular palace block
    c.fill_rect(x0, base - 18, x0 + width, base, stone)
    # shallow roof and cornice
    c.fill_rect(x0 - 1, base - 19, x0 + width + 1, base - 18, dark)
    c.fill_rect(x0 + 1, base - 21, x0 + width - 1, base - 19, roof)
    # projecting center and corner pavilions
    c.fill_rect(x - 4, base - 20, x + 4, base, stone)
    c.fill_rect(x0, base - 20, x0 + 4, base, stone)
    c.fill_rect(x0 + width - 4, base - 20, x0 + width, base, stone)
    c.line(x - 4, base - 20, x - 4, base, dark)
    c.line(x + 4, base - 20, x + 4, base, dark)
    # central triangular pediment
    c.fill_poly([(x - 5, base - 21), (x, base - 25), (x + 5, base - 21)], stone)
    c.line(x - 5, base - 21, x, base - 25, dark)
    c.line(x, base - 25, x + 5, base - 21, dark)
    # four disciplined rows of windows
    for wy in (base - 16, base - 12, base - 8, base - 4):
        for wx in range(x0 + 2, x0 + width - 1, 4):
            c.fill_rect(wx, wy, wx + 1, wy + 2, INK)
    # central portal
    c.fill_rect(x - 1, base - 4, x + 1, base, INK)
    c.fill_circle(x, base - 4, 1, INK)


def draw_vasa_museum(c, x, base):
    """Vasa Museum: the dark angular museum hall with the Vasa's three masts
    rising through it — blackened copper walls, sloping roof planes and red
    mast tops crossed by sparse rigging."""
    darkwall = rgb(62, 66, 62)
    edge = rgb(118, 94, 68)
    mast = rgb(136, 72, 44)
    rope = rgb(150, 140, 112)
    # broad dark faceted museum body
    c.fill_poly([(x - 16, base), (x - 13, base - 12), (x - 3, base - 18), (x + 13, base - 12), (x + 16, base)], darkwall)
    c.line(x - 13, base - 12, x - 3, base - 18, edge)
    c.line(x - 3, base - 18, x + 13, base - 12, edge)
    # facade seams suggesting angular copper panels
    c.line(x - 8, base - 14, x - 10, base, edge)
    c.line(x + 2, base - 16, x + 5, base, edge)
    c.line(x - 12, base - 8, x + 12, base - 8, rgb(38, 42, 40))
    # three tall ship masts piercing far above roof
    masts = [(x - 8, 35), (x, 41), (x + 8, 33)]
    for mx, h in masts:
        top = base - h
        c.line(mx, base - 10, mx, top, mast)
        # yards, widest on the main mast
        span = 8 if mx == x else 5
        c.line(mx - span, top + 5, mx + span, top + 5, mast)
        c.line(mx - span + 1, top + 11, mx + span - 1, top + 11, mast)
        c.set(mx, top - 1, mast)
    # spare triangular rigging lines
    c.line(x - 8, base - 35, x, base - 20, rope)
    c.line(x, base - 41, x + 8, base - 22, rope)
    c.line(x - 8, base - 30, x - 15, base - 12, rope)
    c.line(x + 8, base - 28, x + 15, base - 12, rope)


def draw_riddarholmen_church(c, x, base):
    """Riddarholmen Church: the medieval burial church — brick nave, clustered
    chapels and the unforgettable open cast-iron lattice spire tapering into
    the sky."""
    brick = rgb(148, 76, 52)
    dark = rgb(94, 52, 40)
    iron = rgb(76, 92, 104)
    roof = rgb(64, 78, 84)
    # nave and side chapel mass
    c.fill_rect(x - 12, base - 11, x + 8, base, brick)
    c.fill_poly([(x - 12, base - 11), (x - 4, base - 17), (x + 8, base - 11)], roof)
    c.fill_rect(x + 8, base - 8, x + 13, base, brick)
    c.fill_poly([(x + 8, base - 8), (x + 10, base - 12), (x + 13, base - 8)], roof)
    # pointed windows in the nave
    for wx in range(x - 9, x + 7, 5):
        c.fill_rect(wx, base - 9, wx + 1, base - 3, INK)
        c.line(wx, base - 9, wx + 1, base - 11, INK)
        c.line(wx + 1, base - 11, wx + 2, base - 9, INK)
    # tower base at crossing
    c.fill_rect(x - 3, base - 22, x + 4, base - 10, brick)
    c.line(x - 3, base - 22, x - 3, base - 10, dark)
    c.line(x + 4, base - 22, x + 4, base - 10, dark)
    c.fill_rect(x, base - 20, x + 1, base - 15, INK)
    # open lattice spire: tapering edges plus X braces and horizontal rings
    top = base - 43
    bottom = base - 22
    c.line(x - 3, bottom, x, top, iron)
    c.line(x + 4, bottom, x + 1, top, iron)
    for yy in range(bottom, top + 2, -4):
        t = (bottom - yy) / max(1, bottom - top)
        half = int(3 * (1 - t))
        c.line(x - half, yy, x + half + 1, yy, iron)
        c.line(x - half, yy, x + half, yy - 3, iron)
        c.line(x + half + 1, yy, x - half + 1, yy - 3, iron)
    c.set(x, top - 2, GOLD)


def draw_friends_arena(c, x, base):
    """Friends Arena: the round modern national arena — squat cylindrical bowl,
    ribbed silvery facade, broad horizontal roof bands and small exterior
    stair towers."""
    metal = rgb(154, 164, 162)
    light = rgb(204, 210, 204)
    dark = rgb(82, 94, 94)
    accent = rgb(168, 76, 58)
    # circular/oval arena body with heavy roof cap
    c.fill_ellipse(x, base - 8, 17, 10, metal)
    c.fill_ellipse(x, base - 12, 16, 6, light)
    c.fill_rect(x - 16, base - 12, x + 16, base - 3, metal)
    c.fill_ellipse(x, base - 3, 16, 4, dark)
    # strong horizontal roof stripes
    c.fill_rect(x - 15, base - 16, x + 15, base - 14, dark)
    c.fill_rect(x - 13, base - 18, x + 13, base - 16, light)
    c.line(x - 14, base - 13, x + 14, base - 13, dark)
    # regular vertical ribs around the drum
    for rx in range(x - 14, x + 15, 3):
        c.line(rx, base - 12, rx + 1, base - 4, dark)
    # small red entry portal and side stair towers
    c.fill_rect(x - 2, base - 5, x + 2, base - 1, accent)
    c.fill_rect(x - 18, base - 9, x - 16, base, dark)
    c.fill_rect(x + 16, base - 9, x + 18, base, dark)


LANDMARKS = [
    ("stockholm-city-hall", draw_stockholm_city_hall, 20),
    ("royal-palace-stockholm", draw_royal_palace_stockholm, 56),
    ("vasa-museum", draw_vasa_museum, 94),
    ("riddarholmen-church", draw_riddarholmen_church, 130),
    ("friends-arena", draw_friends_arena, 162),
]
