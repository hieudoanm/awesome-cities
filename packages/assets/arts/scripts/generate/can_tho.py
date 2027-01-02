"""Bespoke landmark portraits for Can Tho."""

from generate.landmark_kit import GOLD, INK, rgb, shade

CITY_ID = "can-tho"

WATER = rgb(52, 112, 154)


def vn_roof(c, x, y, half, color):
    """Vietnamese curved tile roof: concave sweep, hard-lifted eave corners."""
    dark = shade(color, 0.5)
    lite = rgb(min(255, color[0] + 40), min(255, color[1] + 40), min(255, color[2] + 40))
    # concave body rows
    c.line(x - half + 3, y - 3, x + half - 3, y - 3, color)
    c.line(x - half + 2, y - 2, x + half - 2, y - 2, color)
    c.line(x - half + 1, y - 1, x + half - 1, y - 1, color)
    c.line(x - half, y, x + half, y, color)
    # hard-lifted eave corners
    for sx in (-1, 1):
        c.set(x + sx * (half + 1), y - 1, color)
        c.set(x + sx * half, y - 2, color)
        c.set(x + sx * (half + 1), y - 2, dark)
    # ridge band + tile shadow
    c.line(x - half + 4, y - 4, x + half - 4, y - 4, dark)
    c.line(x - half + 1, y - 1, x + half - 1, y - 1, dark)
    c.set(x - half + 2, y - 3, lite)
    return y - 4


def draw_museum(c, x, base):
    """Can Tho Museum: cream modernist block — vertical fins, round medallion
    reliefs and a ground-floor arched loggia."""
    plaster = rgb(222, 210, 184)
    dark = shade(plaster, 0.6)
    lite = rgb(238, 230, 208)
    gold = rgb(176, 136, 72)
    half = 12
    # main rectangular mass with flat parapet
    c.fill_rect(x - half, base - 11, x + half, base, plaster)
    c.line(x - half, base - 11, x + half, base - 11, dark)
    # vertical pilaster fins across the upper facade
    for fx in range(x - half + 2, x + half, 3):
        c.line(fx, base - 10, fx, base - 5, lite)
        c.line(fx + 1, base - 10, fx + 1, base - 5, dark)
    # circular medallion reliefs centred on the facade
    for mx in (x - 5, x, x + 5):
        c.fill_ellipse(mx, base - 8, 1, 1, gold)
    # ground-floor arched loggia: recessed dark arches
    for wx in range(x - half + 2, x + half - 2, 5):
        c.fill_rect(wx, base - 4, wx + 2, base, INK)
        c.set(wx + 1, base - 5, INK)
    # central flag on the parapet
    c.line(x, base - 11, x, base - 16, dark)
    c.fill_rect(x, base - 16, x + 3, base - 15, rgb(190, 48, 48))
    c.line(x - half, base, x + half, base, dark)


def draw_ong_pagoda(c, x, base):
    """Ong Pagoda: Cantonese assembly hall, ornate curved green roofs, red walls."""
    wall = rgb(174, 60, 44)
    roof = rgb(52, 124, 82)
    gold = GOLD
    # lower hall with red columns
    c.fill_rect(x - 9, base - 7, x + 9, base, wall)
    for cxp in (x - 7, x - 3, x + 3, x + 7):
        c.line(cxp, base - 7, cxp, base, shade(wall, 0.6))
    # gilt door frame
    c.fill_rect(x - 1, base - 5, x + 1, base, INK)
    c.line(x - 2, base - 5, x + 2, base - 5, gold)
    # lower roof with strong lift
    y1 = vn_roof(c, x, base - 8, 10, roof)
    # ceramic ridge ornaments
    for ox in (x - 6, x, x + 6):
        c.set(ox, y1 - 1, gold)
    # upper hall + second roof
    c.fill_rect(x - 5, y1 - 5, x + 5, y1 - 1, wall)
    c.fill_rect(x - 1, y1 - 4, x + 1, y1 - 1, INK)
    y2 = vn_roof(c, x, y1 - 5, 7, roof)
    c.line(x, y2 - 1, x, y2 - 3, gold)
    c.line(x - 9, base, x + 9, base, shade(wall, 0.5))


def draw_can_tho_bridge(c, x, base):
    """Can Tho Bridge: twin-pylon cable-stayed bridge over the Hau River."""
    concrete = rgb(196, 196, 182)
    dark = shade(concrete, 0.55)
    c.line(x - 15, base - 3, x + 15, base - 3, concrete)
    for tx in (x - 5, x + 5):
        c.fill_rect(tx - 1, base - 20, tx + 1, base - 3, concrete)
        c.line(tx, base - 20, tx, base - 22, dark)
        for dx in (-10, -6, 6, 10):
            c.line(tx, base - 18, tx + dx, base - 3, concrete)
    c.line(x - 15, base, x + 15, base, WATER)


def draw_binh_thuy(c, x, base):
    """Binh Thuy Temple: southern dinh hall — triple curved green-tile roofs."""
    wall = rgb(198, 132, 64)
    roof = rgb(54, 122, 82)
    # open columned hall
    c.fill_rect(x - 8, base - 8, x + 8, base, wall)
    for cxp in (x - 6, x - 2, x + 2, x + 6):
        c.line(cxp, base - 8, cxp, base, shade(wall, 0.55))
    c.fill_rect(x - 1, base - 5, x + 1, base, INK)
    # three stacked curved roofs
    y1 = vn_roof(c, x, base - 9, 10, roof)
    c.fill_rect(x - 6, y1 - 4, x + 6, y1, wall)
    y2 = vn_roof(c, x, y1 - 4, 7, roof)
    c.fill_rect(x - 4, y2 - 3, x + 4, y2, wall)
    y3 = vn_roof(c, x, y2 - 3, 5, roof)
    c.line(x, y3 - 1, x, y3 - 4, GOLD)
    c.line(x - 8, base, x + 8, base, shade(wall, 0.5))


def draw_ninh_kieu_tower(c, x, base):
    """Ninh Kieu Pier: modern wharf — wide white sail canopy on splayed masts."""
    steel = rgb(208, 210, 200)
    dark = rgb(120, 132, 140)
    sail = rgb(236, 238, 228)
    # splayed tapered masts, well separated
    c.line(x - 8, base - 2, x - 6, base - 15, steel)
    c.line(x - 7, base - 2, x - 5, base - 15, steel)
    c.line(x + 8, base - 2, x + 6, base - 15, steel)
    c.line(x + 7, base - 2, x + 5, base - 15, steel)
    # broad sweeping sail membrane, sagging slightly at centre
    c.fill_poly([(x - 7, base - 16), (x + 7, base - 16),
                 (x + 4, base - 13), (x, base - 12), (x - 4, base - 13)], sail)
    c.line(x - 7, base - 16, x + 7, base - 16, dark)
    c.set(x, base - 17, dark)
    # riverside deck rail
    c.line(x - 11, base - 2, x + 11, base - 2, steel)
    for px in range(x - 11, x + 12, 4):
        c.line(px, base - 2, px, base, steel)
    c.line(x - 12, base, x + 12, base, WATER)


BESPOKE = {
    CITY_ID: [
        ("can-tho-museum", draw_museum, 20),
        ("ong-pagoda", draw_ong_pagoda, 56),
        ("can-tho-bridge", draw_can_tho_bridge, 94),
        ("binh-thuy-temple", draw_binh_thuy, 128),
        ("ninh-kieu-pier-tower", draw_ninh_kieu_tower, 162),
    ]
}
