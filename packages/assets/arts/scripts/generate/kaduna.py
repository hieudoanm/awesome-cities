"""Bespoke landmark portraits for Kaduna — one file per city so parallel
authoring never contends over the monolith.
"""

from generate.landmark_kit import GOLD, INK, paint_dome, rgb


CITY_ID = "kaduna"


def draw_kaduna_central_mosque(c, x, base):
    """Kaduna Central Mosque: the golden-domed landmark — broad prayer
    hall, corner minarets, gleaming cupola."""
    white = rgb(238, 236, 230)
    dark = rgb(192, 190, 184)
    c.fill_rect(x - 8, base - 6, x + 8, base, white)
    for ax in range(x - 6, x + 7, 3):
        c.fill_rect(ax, base - 4, ax + 1, base, rgb(84, 72, 58))
    paint_dome(c, x, base - 6, 4, GOLD, rgb(190, 142, 40))
    c.line(x, base - 10, x, base - 12, GOLD)
    for tx in (x - 10, x + 9):
        c.fill_rect(tx, base - 13, tx + 1, base, white)
        c.fill_rect(tx - 1, base - 9, tx + 2, base - 8, dark)
        c.fill_poly([(tx - 1, base - 13), (tx, base - 16), (tx + 2, base - 13)], rgb(100, 104, 112))
        c.line(tx, base - 16, tx, base - 18, GOLD)


def draw_kaduna_city_hall(c, x, base):
    """Kaduna City Hall: the colonial-modern civic block — white render,
    clock pediment, flag mast."""
    white = rgb(234, 232, 224)
    dark = rgb(188, 186, 178)
    width = 18
    x0 = x - width // 2
    c.fill_rect(x0, base - 8, x0 + width, base, white)
    for ax in range(x0 + 1, x0 + width - 1, 3):
        c.fill_rect(ax, base - 5, ax + 1, base - 2, rgb(100, 128, 148))
    # clock pediment
    c.fill_poly([(x - 3, base - 8), (x, base - 11), (x + 3, base - 8)], white)
    c.fill_circle(x, base - 8, 1, rgb(248, 244, 232))
    c.set(x, base - 8, INK)
    c.line(x - 3, base - 8, x, base - 11, dark)
    c.line(x, base - 11, x, base - 14, dark)


def draw_ahmadu_bello(c, x, base):
    """Ahmadu Bello Stadium: jane drew and maxwell fry's 1965 modernist
    arena — the imposing covered main stand with its long cantilevered
    roof, open concrete terraces curving around."""
    concrete = rgb(206, 200, 190)
    dark = rgb(152, 148, 140)
    green = rgb(90, 148, 88)
    rust = rgb(188, 106, 62)
    width = 26
    x0 = x - width // 2
    # mid-century open terraces — stepped horizontal bands
    c.fill_rect(x0 + 2, base - 4, x0 + width - 2, base, concrete)
    c.line(x0 + 2, base - 3, x0 + width - 2, base - 3, dark)
    c.line(x0 + 2, base - 2, x0 + width - 2, base - 2, dark)
    # tartan track + pitch
    c.fill_rect(x - 7, base - 4, x + 7, base - 1, rust)
    c.fill_rect(x - 4, base - 3, x + 4, base - 1, green)
    # the great modernist cantilever roof — thin slab on slim columns,
    # the longest element of the composition
    c.fill_rect(x - 10, base - 9, x + 10, base - 8, concrete)
    c.line(x - 10, base - 9, x + 10, base - 9, dark)
    for cx in range(x - 9, x + 10, 3):
        c.line(cx, base - 8, cx, base - 4, dark)


def draw_lugard_tower(c, x, base):
    """Lord Lugard Tower: the colonial memorial — square masonry shaft,
    open belfry top, small pyramidal cap."""
    stone = rgb(206, 190, 160)
    dark = rgb(164, 148, 120)
    slate = rgb(98, 102, 110)
    # square shaft
    c.fill_rect(x - 2, base - 14, x + 2, base, stone)
    c.line(x - 2, base - 14, x - 2, base, dark)
    c.line(x + 2, base - 14, x + 2, base, dark)
    # string courses
    c.line(x - 2, base - 6, x + 2, base - 6, dark)
    c.line(x - 2, base - 10, x + 2, base - 10, dark)
    # open belfry
    c.fill_rect(x - 2, base - 17, x + 2, base - 14, stone)
    c.fill_rect(x - 1, base - 16, x + 1, base - 14, INK)
    c.fill_poly([(x - 3, base - 17), (x, base - 20), (x + 3, base - 17)], slate)


def draw_kajuru_castle(c, x, base):
    """Kajuru Castle: the germanic fantasy castle in the nigerian hills —
    granite walls, crenellated towers, conical caps."""
    granite = rgb(172, 160, 146)
    dark = rgb(134, 124, 110)
    slate = rgb(92, 96, 104)
    # curtain walls
    c.fill_rect(x - 10, base - 6, x + 10, base, granite)
    for cx in range(x - 10, x + 11, 2):
        c.set(cx, base - 7, granite)
    # the keep — tall central tower with conical cap
    c.fill_rect(x - 2, base - 12, x + 2, base - 6, granite)
    c.line(x - 2, base - 12, x - 2, base - 6, dark)
    c.fill_poly([(x - 3, base - 12), (x, base - 18), (x + 3, base - 12)], slate)
    c.line(x - 3, base - 12, x, base - 18, dark)
    # flanking turrets
    for tx in (x - 8, x + 6):
        c.fill_rect(tx, base - 9, tx + 2, base - 6, granite)
        c.fill_poly([(tx - 1, base - 9), (tx + 1, base - 13), (tx + 3, base - 9)], slate)
    # window slits
    c.set(x, base - 8, INK)
    c.set(x - 7, base - 7, INK)
    c.set(x + 7, base - 7, INK)


LANDMARKS = [
    ("kaduna-central-mosque", draw_kaduna_central_mosque, 20),
    ("kaduna-city-hall", draw_kaduna_city_hall, 56),
    ("ahmadu-bello-stadium", draw_ahmadu_bello, 94),
    ("lord-lugard-tower", draw_lugard_tower, 130),
    ("kajuru-castle", draw_kajuru_castle, 162),
]
