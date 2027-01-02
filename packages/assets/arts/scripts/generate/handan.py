"""Bespoke landmark portraits for handan — registered into
BESPOKE_LANDMARKS by the loader at the end of generate_capitals.py.
"""

from _ealib import (
    GREY_TILE, RED_WALL, STONE, TEMPLE_GREEN,
    ancient_town, museum_box, office_slab, rgb,
    stadium_bowl, temple_hall, GOLD, INK,
    WHITE_WALL, cliff_buddha, hip_roof, pagoda,
)


def draw_congtai_terrace(c, x, base):
    """Congtai Terrace: King Wuling of Zhao's high black-brick terrace —
    three massive steps carrying the double-eaved Jusheng pavilion."""
    brick = rgb(88, 84, 76)
    dark = rgb(58, 56, 52)
    red = rgb(148, 54, 42)
    # three monumental terrace steps
    c.fill_rect(x - 9, base - 3, x + 9, base, brick)
    c.fill_rect(x - 7, base - 6, x + 7, base - 3, brick)
    c.fill_rect(x - 5, base - 8, x + 5, base - 6, brick)
    for yy in (base - 3, base - 6, base - 8):
        c.line(x - 9, yy, x + 9, yy, dark)
    # small double-eaved pavilion crowning the round upper terrace
    c.fill_rect(x - 3, base - 11, x + 3, base - 8, red)
    hip_roof(c, x - 5, x + 5, base - 11, 2, GREY_TILE)
    hip_roof(c, x - 3, x + 3, base - 13, 1, GREY_TILE)
    c.set(x, base - 15, GOLD)


def draw_xiangtangshan_caves(c, x, base):
    """Xiangtangshan Caves: Northern Qi Buddhist grottoes cut into a warm
    limestone cliff — dark square cave mouths around a central niche."""
    cliff = rgb(178, 142, 100)
    dark = rgb(116, 84, 56)
    # irregular cliff face
    c.fill_poly([(x - 10, base), (x - 8, base - 13), (x - 2, base - 15), (x + 5, base - 13), (x + 10, base)], cliff)
    # central Buddha niche with seated figure
    c.fill_rect(x - 2, base - 10, x + 2, base - 3, dark)
    c.fill_circle(x, base - 8, 1, rgb(202, 168, 124))
    c.fill_rect(x - 1, base - 7, x + 1, base - 4, rgb(202, 168, 124))
    # rows of smaller cave mouths
    for nx, ny in ((x - 6, base - 9), (x + 5, base - 8), (x - 7, base - 4), (x + 4, base - 4)):
        c.fill_rect(nx, ny, nx + 1, ny + 2, INK)
    # chiseled horizontal strata
    c.line(x - 8, base - 3, x + 8, base - 4, dark)


def draw_handan_museum(c, x, base):
    """Handan Museum: a contemporary civic museum evoking a Zhao bronze
    ding — broad dark roof, deep recessed glass, heavy stone side walls."""
    stone = rgb(176, 164, 142)
    bronze = rgb(102, 84, 58)
    glass = rgb(72, 130, 164)
    width = 18
    x0 = x - width // 2
    c.fill_rect(x0, base - 6, x0 + 3, base, stone)
    c.fill_rect(x0 + width - 3, base - 6, x0 + width, base, stone)
    c.fill_rect(x0 + 3, base - 5, x0 + width - 3, base, glass)
    c.fill_rect(x - 1, base - 3, x + 1, base, INK)
    # heavy overhanging roof like a bronze vessel rim
    c.fill_rect(x0 - 1, base - 8, x0 + width + 1, base - 6, bronze)
    c.line(x0 - 1, base - 8, x0 + width + 1, base - 8, rgb(70, 58, 40))


def draw_handan_stadium(c, x, base):
    """Handan Stadium: a compact municipal oval with blue seating and a
    simple curved steel canopy held on two raked masts."""
    concrete = rgb(198, 194, 184)
    blue = rgb(58, 104, 176)
    white = rgb(228, 228, 222)
    dark = rgb(140, 138, 132)
    width = 26
    x0 = x - width // 2
    c.fill_rect(x0 + 2, base - 5, x0 + width - 2, base, concrete)
    c.line(x0 + 4, base - 3, x0 + width - 4, base - 3, blue)
    # asymmetric curved canopy
    c.fill_poly([(x0 + 3, base - 7), (x - 1, base - 10), (x0 + width - 3, base - 7), (x0 + width - 3, base - 6), (x0 + 3, base - 6)], white)
    c.line(x0 + 4, base - 7, x0 + width - 4, base - 7, dark)
    c.line(x0 + 3, base - 5, x - 1, base - 10, dark)
    c.line(x0 + width - 3, base - 5, x + 1, base - 9, dark)


def draw_handan_confucius_temple(c, x, base):
    """Handan Confucius Temple: a ceremonial red gate before the sage's
    hall — broad hip roof, stone terrace and a central tablet."""
    red = rgb(148, 52, 40)
    dark = rgb(102, 38, 30)
    tile = rgb(80, 82, 76)
    # stone terrace and balustrade
    c.fill_rect(x - 8, base - 1, x + 8, base, rgb(176, 170, 154))
    # columned hall
    c.fill_rect(x - 6, base - 7, x + 6, base - 1, red)
    for cx in range(x - 5, x + 6, 3):
        c.line(cx, base - 6, cx, base - 1, dark)
    c.fill_rect(x - 1, base - 5, x + 1, base - 2, rgb(226, 190, 92))
    hip_roof(c, x - 8, x + 8, base - 7, 3, tile)
    c.line(x - 4, base - 9, x + 4, base - 9, dark)
    c.set(x, base - 11, GOLD)


BESPOKE = {
    "handan": [
        ("congtai-terrace", draw_congtai_terrace, 20),
        ("xiangtangshan-caves", draw_xiangtangshan_caves, 56),
        ("handan-museum", draw_handan_museum, 94),
        ("handan-stadium", draw_handan_stadium, 130),
        ("handan-confucius-temple", draw_handan_confucius_temple, 162),
    ]
}
