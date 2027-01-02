"""Bespoke landmark portraits for daejeon — registered into
BESPOKE_LANDMARKS by the loader at the end of generate_capitals.py.
"""

from _ealib import (
    GREY_TILE, STONE, church, city_wall,
    museum_box, rgb, stadium_bowl, tower_block,
    GOLD, INK, RED_WALL, WHITE_WALL,
    hip_roof,
)


def draw_expo_tower(c, x, base):
    """Hanbit Tower: Expo '93's granite evocation of Cheomseongdae, a
    stainless observation band, then the future-pointing cone."""
    granite = rgb(154, 146, 132)
    dark = rgb(104, 98, 88)
    steel = rgb(196, 202, 206)
    # tapered stone lower shaft
    c.fill_poly([(x - 4, base), (x - 1, base - 10), (x + 1, base - 10), (x + 4, base)], granite)
    for yy in range(base - 2, base - 10, -2):
        c.line(x - 2, yy, x + 2, yy - 1, dark)
    # stainless observation deck
    c.fill_rect(x - 4, base - 13, x + 4, base - 10, steel)
    c.line(x - 4, base - 12, x + 4, base - 12, INK)
    # upper cone and mast
    c.fill_poly([(x - 2, base - 13), (x, base - 17), (x + 2, base - 13)], steel)
    c.line(x, base - 17, x, base - 19, GOLD)


def draw_daejeon_world_cup_stadium(c, x, base):
    """Daejeon World Cup Stadium: purple-blue seating under a lightweight
    elliptical membrane roof lifted on slender perimeter masts."""
    concrete = rgb(192, 190, 184)
    purple = rgb(104, 78, 158)
    white = rgb(228, 228, 224)
    dark = rgb(142, 140, 136)
    width = 28
    x0 = x - width // 2
    c.fill_rect(x0 + 2, base - 5, x0 + width - 2, base, concrete)
    c.line(x0 + 3, base - 3, x0 + width - 3, base - 3, purple)
    c.line(x0 + 3, base - 4, x0 + width - 3, base - 4, rgb(72, 104, 170))
    # ring membrane with scalloped lower edge
    c.fill_ellipse(x, base - 8, 13, 2, white)
    for sx in range(x0 + 2, x0 + width - 1, 4):
        c.line(sx, base - 8, sx + 1, base - 6, dark)
    c.line(x0 + 1, base - 8, x0 + width - 1, base - 8, dark)


def draw_bomunsan_fortress(c, x, base):
    """Bomunsan Fortress: Baekje stone ramparts following a ridge — rough
    rectangular blocks stepping over the hill, no grand gatehouse."""
    stone = rgb(142, 136, 122)
    dark = rgb(100, 96, 86)
    hill = rgb(70, 112, 68)
    # forest ridge
    c.fill_poly([(x - 12, base), (x - 5, base - 6), (x + 2, base - 4), (x + 12, base)], hill)
    # irregular stone wall tracing the crest
    pts = [(x - 9, base - 2), (x - 5, base - 6), (x, base - 5), (x + 7, base - 3)]
    for (x1, y1), (x2, y2) in zip(pts, pts[1:]):
        c.line(x1, y1, x2, y2, stone)
        c.line(x1, y1 + 1, x2, y2 + 1, dark)
    # rectangular block joints and the narrow west gate gap
    for bx in range(x - 8, x + 7, 3):
        by = base - 5 if bx < x else base - 4
        c.set(bx, by, dark)
    c.fill_rect(x - 1, base - 5, x, base - 3, hill)


def draw_daejeon_cathedral(c, x, base):
    """Daeheung-dong Cathedral: white 1962 modernism — the 82-metre spire
    shaped like two hands joined in prayer, folded canopy below."""
    white = rgb(232, 230, 220)
    shade_col = rgb(178, 176, 166)
    # tall praying-hands spire: two converging concrete blades
    c.fill_poly([(x - 2, base - 5), (x - 1, base - 16), (x, base - 18), (x, base - 5)], white)
    c.fill_poly([(x + 2, base - 5), (x + 1, base - 16), (x, base - 18), (x, base - 5)], shade_col)
    c.line(x, base - 18, x, base - 19, GOLD)
    # broad low nave and folded-plate entrance canopy
    c.fill_rect(x - 8, base - 5, x + 8, base, white)
    c.fill_poly([(x - 7, base - 5), (x - 4, base - 8), (x, base - 6), (x + 4, base - 8), (x + 7, base - 5)], shade_col)
    c.fill_rect(x - 1, base - 3, x + 1, base, INK)


def draw_daejeon_museum_of_art(c, x, base):
    """Daejeon Museum of Art: a low parkland modernist building — curved
    roof plane over long glass galleries and a deep entry void."""
    concrete = rgb(204, 202, 194)
    glass = rgb(82, 142, 170)
    dark = rgb(140, 138, 132)
    width = 18
    x0 = x - width // 2
    c.fill_rect(x0, base - 5, x0 + width, base, concrete)
    c.fill_rect(x0 + 2, base - 4, x0 + width - 2, base - 1, glass)
    c.fill_rect(x - 1, base - 3, x + 1, base, INK)
    # gently curved roofline dipping toward the lawn
    for dx in range(-width // 2 - 1, width // 2 + 2):
        rise = 2 - abs(dx) // 5
        c.line(x + dx, base - 5, x + dx, base - 5 - rise, concrete)
    c.line(x0 - 1, base - 7, x0 + width + 1, base - 6, dark)


BESPOKE = {
    "daejeon": [
        ("expo-tower", draw_expo_tower, 20),
        ("daejeon-world-cup-stadium", draw_daejeon_world_cup_stadium, 56),
        ("bomunsan-fortress", draw_bomunsan_fortress, 94),
        ("daejeon-cathedral", draw_daejeon_cathedral, 130),
        ("daejeon-museum-of-art", draw_daejeon_museum_of_art, 162),
    ]
}
