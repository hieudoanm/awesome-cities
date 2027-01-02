"""Bespoke landmark portraits for qujing — registered into
BESPOKE_LANDMARKS by the loader at the end of generate_capitals.py.
"""

from _ealib import (
    INK,
    GOLD,
    GREY_TILE,
    RED_WALL,
    STONE,
    TEMPLE_GREEN,
    church,
    mosque,
    museum_box,
    rgb,
    stadium_bowl,
    temple_hall,
)


def draw_qujing_cultural_and_sports_park(c, x, base):
    """Qujing Cultural and Sports Park: the pearl-of-the-source arena —
    sweeping leaf-shaped canopy over one flank, forested park edge."""
    white = rgb(234, 236, 238)
    dark = rgb(180, 182, 186)
    leaf = rgb(110, 150, 100)
    width = 24
    x0 = x - width // 2
    c.fill_rect(x0 + 2, base - 4, x0 + width - 2, base, rgb(130, 136, 142))
    c.line(x0 + 2, base - 4, x0 + width - 2, base - 4, dark)
    # leaf-shaped canopy — curved shell with vein rib lines
    c.fill_poly([(x0 + 3, base - 4), (x0 + 5, base - 10), (x0 + width - 4, base - 6), (x0 + width - 2, base - 4)], white)
    c.line(x0 + 5, base - 10, x0 + width - 4, base - 6, dark)
    for px in range(x0 + 6, x0 + width - 4, 4):
        c.line(px, base - 8, px + 1, base - 5, dark)
    # forested park edge — tree tufts
    c.fill_circle(x0 + width + 1, base - 2, 1, leaf)
    c.fill_circle(x0 - 1, base - 1, 1, leaf)


def draw_qujing_museum(c, x, base):
    """Qujing Museum: the cuan-culture museum — dark bronze-toned mass with
    the great cuan stele slab motif standing before the entry."""
    bronze = rgb(120, 96, 68)
    dark = rgb(88, 68, 46)
    stone = rgb(180, 176, 168)
    width = 16
    x0 = x - width // 2
    # dark bronze mass — heavy museum block
    c.fill_rect(x0 + 2, base - 6, x0 + width, base, bronze)
    c.line(x0 + 2, base - 6, x0 + width, base - 6, dark)
    # horizontal register lines — bronze bands
    c.line(x0 + 2, base - 4, x0 + width, base - 4, dark)
    # entry void
    c.fill_rect(x0 + width - 5, base - 2, x0 + width - 3, base, INK)
    # the cuan stele — upright inscribed slab before the entry
    c.fill_rect(x0 - 1, base - 7, x0 + 2, base, stone)
    c.line(x0 - 1, base - 7, x0 + 2, base - 7, dark)
    # stele inscription hints
    for yy in range(base - 6, base - 1, 2):
        c.line(x0, yy, x0 + 1, yy, dark)


def draw_qujing_confucius_temple(c, x, base):
    """Qujing Confucius Temple: the yunnan wenmiao — red dacheng hall with
    double eaves, stone tortoise stele crouching before the court."""
    red = rgb(160, 62, 46)
    dark = rgb(120, 44, 34)
    roof = rgb(80, 82, 88)
    stone = rgb(190, 186, 178)
    # double-eaved red hall
    c.fill_rect(x - 4, base - 4, x + 4, base, red)
    c.fill_rect(x - 1, base - 3, x + 1, base, INK)
    c.fill_poly([(x - 5, base - 4), (x - 4, base - 6), (x + 4, base - 6), (x + 5, base - 4)], roof)
    c.fill_rect(x - 3, base - 8, x + 3, base - 6, red)
    c.fill_poly([(x - 4, base - 8), (x - 3, base - 10), (x + 3, base - 10), (x + 4, base - 8)], roof)
    c.line(x - 4, base - 8, x - 3, base - 10, INK)
    # the stone tortoise stele — crouching creature bearing a slab
    c.fill_ellipse(x + 7, base, 2, 1, stone)
    c.fill_rect(x + 6, base - 5, x + 8, base - 1, stone)
    c.line(x + 6, base - 5, x + 8, base - 5, dark)


def draw_qujing_mosque(c, x, base):
    """Qujing Mosque: the yunnan hui mosque — chinese courtyard hall with
    green tile roof, moon-viewing tower at the gate."""
    wall = rgb(226, 216, 198)
    dark = rgb(180, 170, 152)
    green = rgb(78, 130, 88)
    green_d = rgb(56, 96, 66)
    # courtyard hall — timber-front mass
    c.fill_rect(x - 5, base - 4, x + 2, base, wall)
    c.line(x - 5, base - 4, x + 2, base - 4, dark)
    c.fill_rect(x - 2, base - 3, x, base, INK)
    # green tile roof — sweeping
    c.fill_poly([(x - 6, base - 4), (x - 5, base - 7), (x + 3, base - 7), (x + 4, base - 4)], green)
    c.line(x - 6, base - 4, x - 5, base - 7, green_d)
    # moon-viewing tower — the gatehouse lookout with crescent
    c.fill_rect(x + 5, base - 8, x + 7, base, wall)
    c.fill_poly([(x + 4, base - 8), (x + 6, base - 10), (x + 8, base - 8)], green)
    c.line(x + 6, base - 10, x + 6, base - 12, green_d)
    c.fill_circle(x + 6, base - 13, 1, GOLD)
    c.set(x + 6, base - 13, rgb(32, 34, 42))


def draw_qujing_church(c, x, base):
    """Qujing Church: the yunnan mission church — white gabled nave, slim
    red-cross steeple over the plateau town."""
    white = rgb(240, 238, 232)
    dark = rgb(192, 188, 180)
    slate = rgb(90, 92, 98)
    red = rgb(200, 60, 50)
    # gabled nave — white
    c.fill_rect(x - 4, base - 4, x + 4, base, white)
    c.fill_poly([(x - 4, base - 4), (x, base - 7), (x + 4, base - 4)], white)
    c.line(x - 4, base - 4, x, base - 7, dark)
    c.line(x, base - 7, x + 4, base - 4, dark)
    c.fill_rect(x - 1, base - 3, x, base - 1, INK)
    # slim steeple — slate spire with red cross
    c.fill_rect(x + 5, base - 6, x + 7, base, white)
    c.fill_poly([(x + 5, base - 6), (x + 6, base - 10), (x + 7, base - 6)], slate)
    c.line(x + 6, base - 10, x + 6, base - 12, red)
    c.line(x + 5, base - 11, x + 7, base - 11, red)



BESPOKE = {
    "qujing": [
        ("qujing-cultural-and-sports-park", draw_qujing_cultural_and_sports_park, 20),
        ("qujing-museum", draw_qujing_museum, 56),
        ("qujing-confucius-temple", draw_qujing_confucius_temple, 94),
        ("qujing-mosque", draw_qujing_mosque, 130),
        ("qujing-church", draw_qujing_church, 162),
    ]
}
