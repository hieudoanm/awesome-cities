"""Bespoke landmark portraits for zibo — registered into
BESPOKE_LANDMARKS by the loader at the end of generate_capitals.py.
"""

from _ealib import (
    GREY_TILE, IMPERIAL_YELLOW, RED_WALL, STONE,
    ancient_town, museum_box, stadium_bowl, temple_hall,
    GOLD, INK, hip_roof, pagoda,
    rgb,
)


def draw_zibo_ceramic_museum(c, x, base):
    """Zibo Ceramic and Glass Museum: the modern cultural-center hall
    pierced by a towering brick-red mantou kiln cone."""
    glass = rgb(78, 142, 176)
    concrete = rgb(196, 194, 184)
    kiln = rgb(154, 72, 46)
    dark = rgb(106, 54, 38)
    # broad five-storey cultural-center block
    c.fill_rect(x - 10, base - 6, x + 10, base, concrete)
    c.fill_rect(x - 9, base - 5, x + 9, base - 2, glass)
    # huge inclined truncated kiln form bursting through the facade
    c.fill_poly([(x - 2, base), (x, base - 13), (x + 5, base - 12), (x + 4, base)], kiln)
    c.line(x, base - 13, x + 5, base - 12, dark)
    c.fill_rect(x, base - 3, x + 2, base, INK)
    # tiled kiln texture bands
    for yy in range(base - 10, base - 1, 3):
        c.line(x, yy, x + 4, yy + 1, dark)


def draw_qi_kingdom_museum(c, x, base):
    """Qi Kingdom History Museum: a blue-grey brick ancient castle — windowless
    crenellated walls and round arched gates echoing the Qi city ruins."""
    brick = rgb(118, 116, 108)
    dark = rgb(82, 80, 76)
    width = 18
    x0 = x - width // 2
    c.fill_rect(x0, base - 7, x0 + width, base, brick)
    # crenellations all around the top
    for bx in range(x0, x0 + width, 3):
        c.fill_rect(bx, base - 9, bx + 1, base - 7, brick)
    # twin masses recalling great and small cities joined together
    c.fill_rect(x + 4, base - 10, x + 8, base - 7, brick)
    c.line(x0, base - 7, x0 + width, base - 7, dark)
    # round arched entry
    c.fill_rect(x - 2, base - 3, x + 2, base, INK)
    c.fill_ellipse(x, base - 3, 2, 2, INK)
    c.set(x, base - 9, GOLD)


def draw_zibo_sports_center_stadium(c, x, base):
    """Zibo Sports Center Stadium: circular modern arena with a white cable-ring
    roof and warm terracotta seating bowl."""
    concrete = rgb(198, 194, 184)
    terracotta = rgb(178, 88, 52)
    white = rgb(228, 230, 228)
    dark = rgb(132, 132, 128)
    width = 27
    x0 = x - width // 2
    c.fill_rect(x0 + 2, base - 5, x0 + width - 2, base, concrete)
    c.fill_rect(x0 + 4, base - 4, x0 + width - 4, base - 2, terracotta)
    # tensioned ring roof with radial spokes
    c.fill_ellipse(x, base - 7, 12, 3, white)
    c.fill_ellipse(x, base - 7, 5, 1, rgb(72, 124, 80))
    for dx in range(-10, 11, 4):
        c.line(x, base - 7, x + dx, base - 8 + abs(dx) // 6, dark)
    for fx in (x0 + 1, x0 + width - 1):
        c.line(fx, base, fx, base - 9, dark)


def draw_zhoucun_ancient_city(c, x, base):
    """Zhoucun Ancient City: the historic silk-market street — grey brick
    shophouses with ornate signboards under continuous tiled eaves."""
    brick = rgb(142, 134, 120)
    timber = rgb(108, 70, 44)
    tile = rgb(70, 74, 70)
    red = rgb(150, 54, 40)
    # continuous rows of shophouses
    c.fill_rect(x - 10, base - 5, x + 10, base, brick)
    hip_roof(c, x - 11, x + 11, base - 5, 2, tile)
    for sx in (x - 7, x, x + 7):
        c.fill_rect(sx - 2, base - 4, sx + 1, base - 2, red)
        c.fill_rect(sx - 1, base - 2, sx, base, timber)
    # central market arch/signboard
    c.fill_rect(x - 2, base - 8, x + 2, base - 5, red)
    hip_roof(c, x - 4, x + 4, base - 8, 1, tile)
    c.set(x, base - 9, GOLD)


def draw_liaozhai_temple(c, x, base):
    """Liaozhai Temple: Pu Songling's ghost-story garden — grey tiled gate
    and courtyard halls, marked by the small white fox of the tales."""
    brick = rgb(150, 140, 122)
    timber = rgb(112, 72, 44)
    tile = rgb(68, 72, 68)
    white = rgb(230, 228, 216)
    # courtyard wall and central gatehouse
    c.fill_rect(x - 10, base - 3, x + 10, base, brick)
    c.fill_rect(x - 3, base - 7, x + 3, base, timber)
    hip_roof(c, x - 5, x + 5, base - 7, 2, tile)
    c.fill_rect(x - 1, base - 4, x + 1, base, INK)
    # small white fox seated beside the gate
    c.fill_poly([(x + 6, base), (x + 7, base - 3), (x + 8, base)], white)
    c.line(x + 8, base - 1, x + 10, base - 3, white)
    c.set(x + 7, base - 2, INK)


BESPOKE = {
    "zibo": [
        ("zibo-ceramic-museum", draw_zibo_ceramic_museum, 20),
        ("qi-kingdom-museum", draw_qi_kingdom_museum, 56),
        ("zibo-sports-center-stadium", draw_zibo_sports_center_stadium, 94),
        ("zhoucun-ancient-city", draw_zhoucun_ancient_city, 130),
        ("liaozhai-temple", draw_liaozhai_temple, 162),
    ]
}
