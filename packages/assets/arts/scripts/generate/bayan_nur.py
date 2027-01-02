"""Bespoke landmark portraits for bayan-nur — registered into
BESPOKE_LANDMARKS by the loader at the end of generate_capitals.py.
"""

from _ealib import (
    INK,
    GOLD,
    GREY_TILE,
    STONE,
    TEMPLE_GREEN,
    ancient_town,
    church,
    mosque,
    museum_box,
    rgb,
    stadium_bowl,
)


def draw_yinshan_rock_paintings(c, x, base):
    """Yinshan Rock Paintings: the petroglyph cliffs — ochre stone slab face
    pecked with ancient stick-figure hunters and ibex, desert varnish dark."""
    rock = rgb(172, 128, 88)
    dark = rgb(132, 94, 62)
    peck = rgb(238, 220, 190)
    # the cliff face — big ochre slab with a sloped top
    c.fill_poly([(x - 8, base), (x - 6, base - 9), (x + 5, base - 10), (x + 8, base)], rock)
    c.line(x - 6, base - 9, x + 5, base - 10, dark)
    c.line(x - 8, base, x - 6, base - 9, dark)
    # petroglyph figures — pecked light marks: an ibex and hunters
    c.line(x - 4, base - 7, x - 1, base - 7, peck)
    c.line(x - 3, base - 7, x - 3, base - 5, peck)
    c.set(x - 1, base - 8, peck)
    c.set(x - 5, base - 8, peck)
    c.line(x + 1, base - 6, x + 1, base - 4, peck)
    c.line(x, base - 5, x + 2, base - 5, peck)
    c.line(x + 3, base - 8, x + 4, base - 6, peck)
    c.set(x + 4, base - 8, peck)


def draw_bayannur_museum(c, x, base):
    """Bayannur Museum: the yellow-river bend regional museum — curved modern
    facade like a river meander, blue glass band, mongolian steppe horizon."""
    white = rgb(232, 230, 224)
    dark = rgb(182, 180, 174)
    blue = rgb(90, 140, 180)
    width = 18
    x0 = x - width // 2
    # curved facade — sweeping asymmetric mass
    c.fill_poly([(x0, base), (x0 + 2, base - 7), (x0 + width - 3, base - 5), (x0 + width, base)], white)
    c.line(x0 + 2, base - 7, x0 + width - 3, base - 5, dark)
    # the blue glass band following the curve
    c.fill_poly([(x0 + 1, base - 3), (x0 + 2, base - 5), (x0 + width - 3, base - 4), (x0 + width - 1, base - 2)], blue)
    # steppe-flat entry plaza line
    c.line(x0 - 1, base, x0 + width + 1, base, dark)


def draw_bayannur_stadium(c, x, base):
    """Bayannur Stadium: the irrigation-district arena — low open ring on the
    steppe edge, single curved canopy over the west stand, big sky."""
    concrete = rgb(196, 192, 184)
    dark = rgb(152, 148, 142)
    width = 22
    x0 = x - width // 2
    # low open ring — modest height
    c.fill_rect(x0 + 2, base - 3, x0 + width - 2, base, concrete)
    c.line(x0 + 2, base - 3, x0 + width - 2, base - 3, dark)
    # single curved canopy — one shallow arc over the west half
    c.fill_ellipse(x0 + 8, base - 7, 7, 2, rgb(226, 228, 230))
    c.fill_rect(x0 + 2, base - 6, x0 + width - 2, base - 3, rgb(32, 34, 42))
    c.fill_rect(x0 + 2, base - 3, x0 + width - 2, base, concrete)
    c.line(x0 + 2, base - 3, x0 + width - 2, base - 3, dark)
    c.fill_ellipse(x0 + 8, base - 7, 7, 2, rgb(226, 228, 230))
    c.line(x0 + 2, base - 8, x0 + 14, base - 8, dark)


def draw_bayannur_mosque(c, x, base):
    """Bayannur Mosque: the hui chinese-style mosque — prayer hall under green
    chinese tiled roofs with upturned eaves, minaret as a small pagoda tower."""
    wall = rgb(226, 216, 198)
    dark = rgb(180, 170, 152)
    green = rgb(78, 130, 88)
    green_d = rgb(56, 96, 66)
    # prayer hall — chinese timber-front mass
    c.fill_rect(x - 5, base - 4, x + 3, base, wall)
    c.line(x - 5, base - 4, x + 3, base - 4, dark)
    c.fill_rect(x - 1, base - 3, x + 1, base, INK)
    # green chinese roof — upturned eaves
    c.fill_poly([(x - 7, base - 4), (x - 5, base - 7), (x + 5, base - 7), (x + 5, base - 4)], green)
    c.line(x - 7, base - 4, x - 5, base - 7, green_d)
    # the pagoda-minaret — small three-tier tower behind
    c.fill_rect(x + 4, base - 6, x + 6, base, wall)
    c.fill_poly([(x + 3, base - 6), (x + 5, base - 8), (x + 7, base - 6)], green)
    c.fill_rect(x + 4, base - 10, x + 6, base - 8, wall)
    c.fill_poly([(x + 3, base - 10), (x + 5, base - 12), (x + 7, base - 10)], green)
    c.line(x + 5, base - 12, x + 5, base - 13, GOLD)


def draw_bayannur_catholic_church(c, x, base):
    """Bayannur Catholic Church: the small brick mission church of the loop —
    red brick nave, single gabled front with cross, squat corner tower."""
    brick = rgb(172, 88, 62)
    dark = rgb(132, 64, 46)
    roof = rgb(90, 76, 66)
    # nave — simple brick mass
    c.fill_rect(x - 4, base - 4, x + 4, base, brick)
    c.line(x - 4, base - 4, x + 4, base - 4, dark)
    c.fill_rect(x - 1, base - 3, x + 1, base, INK)
    # gabled front — triangular pediment face
    c.fill_poly([(x - 4, base - 4), (x, base - 8), (x + 4, base - 4)], brick)
    c.line(x - 4, base - 4, x, base - 8, dark)
    c.line(x, base - 8, x + 4, base - 4, dark)
    # round window in the gable
    c.fill_circle(x, base - 5, 1, dark)
    # cross on the gable point
    c.line(x, base - 8, x, base - 11, INK)
    c.line(x - 1, base - 10, x + 1, base - 10, INK)



BESPOKE = {
    "bayan-nur": [
        ("yinshan-rock-paintings", draw_yinshan_rock_paintings, 20),
        ("bayannur-museum", draw_bayannur_museum, 56),
        ("bayannur-stadium", draw_bayannur_stadium, 94),
        ("bayannur-mosque", draw_bayannur_mosque, 130),
        ("bayannur-catholic-church", draw_bayannur_catholic_church, 162),
    ]
}
