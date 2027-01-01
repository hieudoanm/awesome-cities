"""Bespoke landmark portraits for Warsaw — registered into BESPOKE_LANDMARKS
by the loader at the end of generate_capitals.py. One file per city so
parallel authoring never contends over the monolith.
"""

from generate_capitals import GOLD, INK, paint_dome, rgb


CITY_ID = "warsaw"


def draw_palace_of_culture_and_science(c, x, base):
    """Palace of Culture and Science: Warsaw's Stalinist wedding cake —
    broad stepped shoulders flowing into a tiered central tower, vertical
    window ribs, clock-like crown and the long needle spire."""
    stone = rgb(214, 196, 156)
    dark = rgb(160, 142, 104)
    glass = rgb(72, 94, 112)
    # low symmetric side wings
    c.fill_rect(x - 14, base - 6, x + 14, base, stone)
    c.fill_rect(x + 10, base - 6, x + 14, base, dark)
    c.fill_rect(x - 10, base - 11, x + 10, base - 6, stone)
    c.fill_rect(x + 7, base - 11, x + 10, base - 6, dark)
    # window rhythm in the wings
    for wy in (base - 4, base - 8):
        for wx in range(x - 12, x + 13, 4):
            c.set(wx, wy, glass)
    # central tower stepping inward through three tiers
    c.fill_rect(x - 7, base - 17, x + 7, base - 11, stone)
    c.fill_rect(x + 5, base - 17, x + 7, base - 11, dark)
    c.fill_rect(x - 5, base - 25, x + 5, base - 17, stone)
    c.fill_rect(x + 4, base - 25, x + 5, base - 17, dark)
    c.fill_rect(x - 3, base - 34, x + 3, base - 25, stone)
    c.fill_rect(x + 2, base - 34, x + 3, base - 25, dark)
    # strong vertical ribbing — the palace reads as dense verticals
    for dx in (-4, -2, 0, 2, 4):
        c.line(x + dx, base - 24, x + dx, base - 13, glass)
    for dx in (-1, 1):
        c.line(x + dx, base - 33, x + dx, base - 26, glass)
    # small clock-face-like pale crown panels
    c.fill_rect(x - 2, base - 32, x + 2, base - 29, rgb(232, 220, 184))
    c.line(x - 2, base - 30, x + 2, base - 30, dark)
    # parapet fins and the signature long mast
    for dx in (-5, 5):
        c.line(x + dx, base - 25, x + dx, base - 28, stone)
    c.line(x, base - 34, x, base - 46, dark)
    c.set(x, base - 47, GOLD)


def draw_royal_castle_warsaw(c, x, base):
    """Royal Castle Warsaw: the reconstructed riverside royal palace — long
    warm red facade, regular white windows, and the tall central clock tower
    with its verdigris cupola above the castle-square entrance."""
    brick = rgb(176, 82, 58)
    dark = rgb(128, 54, 40)
    cream = rgb(238, 224, 192)
    copper = rgb(74, 126, 98)
    copper_dark = rgb(52, 94, 74)
    width = 34
    x0 = x - width // 2
    # broad red palace wings
    c.fill_rect(x0, base - 9, x0 + width, base, brick)
    c.fill_rect(x0 + width - 4, base - 9, x0 + width, base, dark)
    c.line(x0, base - 9, x0 + width, base - 9, cream)
    # repetitive white-framed windows in two rows
    for wy in (base - 4, base - 7):
        for wx in range(x0 + 2, x0 + width - 1, 4):
            c.fill_rect(wx, wy - 1, wx + 1, wy, cream)
            c.set(wx, wy - 1, INK)
    # central clock tower mass rising from the facade
    c.fill_rect(x - 4, base - 21, x + 4, base, brick)
    c.line(x - 4, base - 21, x - 4, base, dark)
    c.line(x + 4, base - 21, x + 4, base, dark)
    # clock face high on the tower
    c.fill_circle(x, base - 16, 3, cream)
    c.set(x, base - 16, INK)
    c.line(x, base - 16, x, base - 18, INK)
    # belfry windows and cornice
    c.fill_rect(x - 2, base - 12, x - 1, base - 9, INK)
    c.fill_rect(x + 1, base - 12, x + 2, base - 9, INK)
    c.fill_rect(x - 5, base - 23, x + 5, base - 21, cream)
    # verdigris cupola and spire
    paint_dome(c, x, base - 23, 4, copper, copper_dark)
    c.fill_rect(x - 1, base - 29, x + 1, base - 27, cream)
    c.line(x, base - 29, x, base - 32, GOLD)
    # central entrance arch
    c.fill_rect(x - 1, base - 5, x + 1, base, INK)
    c.fill_circle(x, base - 5, 1, INK)


def draw_sigismunds_column(c, x, base):
    """Sigismund's Column: the tall seventeenth-century Corinthian column in
    Castle Square — stepped stone pedestal, slender shaft, and King Sigismund
    standing above with cross and sword."""
    stone = rgb(204, 188, 154)
    dark = rgb(154, 138, 106)
    bronze = rgb(82, 92, 76)
    # broad stepped pedestal
    c.fill_rect(x - 7, base - 1, x + 7, base, dark)
    c.fill_rect(x - 6, base - 3, x + 6, base - 1, stone)
    c.fill_rect(x - 4, base - 6, x + 4, base - 3, stone)
    c.line(x - 6, base - 3, x + 6, base - 3, dark)
    # tall smooth column shaft and capital
    c.fill_rect(x - 2, base - 27, x + 2, base - 6, stone)
    c.line(x - 2, base - 27, x - 2, base - 6, dark)
    c.line(x + 2, base - 27, x + 2, base - 6, dark)
    for wy in range(base - 24, base - 8, 5):
        c.line(x - 1, wy, x + 1, wy, dark)
    c.fill_rect(x - 3, base - 29, x + 3, base - 27, stone)
    c.line(x - 3, base - 29, x + 3, base - 29, dark)
    # the king: tiny upright bronze figure with the cross raised in one hand
    sy = base - 30
    c.line(x, sy, x, sy - 5, bronze)
    c.line(x - 1, sy - 2, x + 1, sy - 2, bronze)
    c.line(x + 1, sy - 3, x + 3, sy - 5, bronze)
    c.line(x + 3, sy - 5, x + 3, sy - 8, bronze)
    c.line(x + 2, sy - 7, x + 4, sy - 7, bronze)
    c.line(x - 1, sy - 3, x - 3, sy - 4, bronze)
    c.set(x, sy - 6, bronze)


def draw_warsaw_uprising_monument(c, x, base):
    """Warsaw Uprising Monument: the dramatic bronze memorial — fractured
    stone slabs, insurgents climbing through the ruins, and one figure
    bursting forward from the broken architectural mass."""
    bronze = rgb(82, 88, 72)
    bronze_dark = rgb(48, 54, 44)
    stone = rgb(132, 122, 104)
    dark = rgb(86, 78, 66)
    # irregular rubble base
    c.fill_poly([(x - 15, base), (x - 11, base - 4), (x + 8, base - 3), (x + 14, base)], stone)
    c.fill_poly([(x - 9, base - 3), (x - 4, base - 8), (x + 6, base - 5), (x + 9, base)], dark)
    # fractured rectangular slab rising and leaning right
    c.fill_poly(
        [(x - 1, base - 4), (x + 2, base - 21), (x + 9, base - 19), (x + 7, base - 3)],
        bronze,
    )
    c.line(x + 2, base - 21, x + 9, base - 19, bronze_dark)
    c.line(x - 1, base - 4, x + 2, base - 21, bronze_dark)
    # broken notch and empty window-like holes in the slab
    c.fill_rect(x + 3, base - 15, x + 5, base - 12, INK)
    c.fill_rect(x + 4, base - 9, x + 6, base - 6, INK)
    c.set(x + 7, base - 20, INK)
    # insurgent figures: compact limbs and heads, climbing out of the rubble
    figures = [
        (x - 10, base - 5, -1),
        (x - 5, base - 10, 1),
        (x + 9, base - 8, 1),
    ]
    for fx, fy, direction in figures:
        c.line(fx, fy, fx, fy - 3, bronze_dark)
        c.set(fx, fy - 4, bronze_dark)
        c.line(fx, fy - 2, fx + direction * 3, fy - 4, bronze_dark)
        c.line(fx, fy, fx - direction * 2, fy + 2, bronze_dark)
        c.line(fx, fy, fx + direction * 2, fy + 1, bronze_dark)
    # long rifle-like diagonal silhouette carried by the central figure
    c.line(x - 7, base - 13, x + 2, base - 17, bronze_dark)


def draw_national_stadium_warsaw(c, x, base):
    """National Stadium Warsaw: the red-and-white oval bowl — woven lattice
    cladding in national colours, pale sweeping roof ring, cable lines and a
    slim central mast above the pitch."""
    red = rgb(188, 48, 48)
    red_dark = rgb(138, 34, 38)
    white = rgb(232, 232, 226)
    dark = rgb(146, 148, 148)
    # low elliptical bowl mass
    c.fill_rect(x - 16, base - 9, x + 16, base, white)
    c.fill_rect(x + 12, base - 9, x + 16, base, dark)
    # red woven lattice bands crossing the white cladding
    for wx in range(x - 15, x + 12, 6):
        c.line(wx, base - 8, wx + 5, base, red)
        c.line(wx + 5, base - 8, wx, base, red_dark)
    # horizontal tier seams soften the weave into stadium bands
    c.line(x - 16, base - 6, x + 16, base - 6, dark)
    c.line(x - 16, base - 3, x + 16, base - 3, dark)
    # pale oval roof rim
    c.fill_poly(
        [(x - 17, base - 10), (x - 13, base - 13), (x + 13, base - 13), (x + 17, base - 10), (x + 15, base - 9), (x - 15, base - 9)],
        white,
    )
    c.line(x - 13, base - 13, x + 13, base - 13, dark)
    # central needle mast and sparse cable fan
    c.line(x, base - 13, x, base - 34, dark)
    for cx in range(x - 13, x + 14, 5):
        c.line(x, base - 30, cx, base - 13, dark)
    c.set(x, base - 35, red)


LANDMARKS = [
    ("palace-of-culture-and-science", draw_palace_of_culture_and_science, 20),
    ("royal-castle-warsaw", draw_royal_castle_warsaw, 56),
    ("sigismund-s-column", draw_sigismunds_column, 94),
    ("warsaw-uprising-monument", draw_warsaw_uprising_monument, 130),
    ("national-stadium-warsaw", draw_national_stadium_warsaw, 162),
]
