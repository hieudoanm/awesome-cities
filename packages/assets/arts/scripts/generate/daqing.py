"""Bespoke landmark portraits for daqing — registered into
BESPOKE_LANDMARKS by the loader at the end of generate_capitals.py.
"""

from _ealib import (
    GREY_TILE, STONE, monument_column, museum_box,
    stadium_bowl, tv_tower, GOLD, INK,
    RED_WALL, WHITE_WALL, rgb,
)


def draw_iron_man_wang_jinxi_memorial(c, x, base):
    """Iron Man Wang Jinxi Memorial: the oil-worker hero in a heavy winter
    coat, one arm thrust forward, on a plain granite plinth."""
    granite = rgb(154, 148, 138)
    bronze = rgb(116, 82, 48)
    dark = rgb(82, 58, 36)
    c.fill_rect(x - 4, base - 3, x + 4, base, granite)
    c.fill_rect(x - 3, base - 5, x + 3, base - 3, rgb(172, 166, 154))
    # bulky parka figure: legs, quilted torso, head, outthrust arm
    c.fill_rect(x - 1, base - 10, x + 1, base - 5, bronze)
    c.fill_rect(x - 2, base - 8, x + 2, base - 6, bronze)
    c.fill_circle(x, base - 11, 1, bronze)
    c.line(x + 1, base - 8, x + 4, base - 10, bronze)
    c.line(x - 1, base - 7, x + 1, base - 7, dark)


def draw_daqing_museum(c, x, base):
    """Daqing Museum: a broad horizontal museum mass with glass galleries
    and an oil-drop-like dark central entrance."""
    stone = rgb(198, 194, 182)
    glass = rgb(78, 138, 170)
    dark = rgb(132, 128, 120)
    width = 18
    x0 = x - width // 2
    c.fill_rect(x0, base - 5, x0 + width, base, stone)
    c.fill_rect(x0 + 2, base - 4, x0 + width - 2, base - 2, glass)
    # droplet/arched black entrance breaking the slab
    c.fill_rect(x - 1, base - 4, x + 1, base, INK)
    c.set(x, base - 5, INK)
    # shallow stepped roof band
    c.fill_rect(x0 + 1, base - 6, x0 + width - 1, base - 5, stone)
    c.line(x0, base - 5, x0 + width, base - 5, dark)


def draw_daqing_olympic_stadium(c, x, base):
    """Daqing Olympic Stadium: a cold-climate oval with a deep sheltering
    crescent roof and red running track glimpsed inside."""
    concrete = rgb(202, 202, 196)
    dark = rgb(148, 148, 142)
    red = rgb(168, 66, 48)
    width = 28
    x0 = x - width // 2
    c.fill_rect(x0 + 2, base - 5, x0 + width - 2, base, concrete)
    c.fill_rect(x0 + 5, base - 3, x0 + width - 5, base - 2, red)
    c.fill_rect(x0 + 7, base - 3, x0 + width - 7, base - 2, rgb(70, 126, 76))
    # deep crescent canopy only over the main side
    c.fill_poly([(x0 + 2, base - 7), (x - 2, base - 10), (x0 + width - 4, base - 8), (x0 + width - 4, base - 6), (x0 + 2, base - 6)], rgb(230, 230, 224))
    c.line(x0 + 2, base - 7, x0 + width - 4, base - 8, dark)


def draw_daqing_oil_field_monument(c, x, base):
    """Daqing Oil Field Monument: the nodding-donkey pumpjack — the oil
    city's true emblem — black beam, horse head, lattice mast."""
    steel = rgb(50, 56, 62)
    rust = rgb(148, 78, 44)
    # lattice A-frame mast
    c.line(x - 3, base, x, base - 8, steel)
    c.line(x + 3, base, x, base - 8, steel)
    c.line(x - 2, base - 3, x + 2, base - 3, steel)
    c.line(x - 1, base - 5, x + 1, base - 6, steel)
    # rocking beam and horse-head weight
    c.line(x - 6, base - 8, x + 5, base - 10, rust)
    c.fill_rect(x - 7, base - 8, x - 5, base - 6, rust)
    c.line(x + 5, base - 10, x + 5, base - 4, steel)
    c.fill_rect(x + 4, base - 4, x + 6, base - 3, steel)
    c.fill_rect(x - 8, base, x + 8, base, rgb(132, 96, 62))


def draw_daqing_radio_tv_tower(c, x, base):
    """Daqing Radio and TV Tower: 260m all-steel hexagonal lattice, wide
    splayed base, stacked observation platforms and long antenna mast."""
    steel = rgb(150, 154, 158)
    dark = rgb(94, 100, 106)
    # broad hexagonal lattice tapering upward
    c.fill_poly([(x - 5, base), (x - 1, base - 11), (x + 1, base - 11), (x + 5, base)], steel)
    for yy in range(base - 2, base - 11, -3):
        c.line(x - 3, yy, x + 3, yy - 1, dark)
        c.line(x - 3, yy - 1, x + 3, yy, dark)
    # three clustered platform decks near the top
    c.fill_rect(x - 3, base - 14, x + 3, base - 11, steel)
    c.line(x - 4, base - 13, x + 4, base - 13, dark)
    c.line(x - 4, base - 12, x + 4, base - 12, dark)
    # quadrilateral antenna mast
    c.line(x, base - 14, x, base - 20, dark)
    c.line(x - 1, base - 17, x + 1, base - 17, dark)
    c.set(x, base - 21, GOLD)


BESPOKE = {
    "daqing": [
        ("iron-man-wang-jinxi-memorial", draw_iron_man_wang_jinxi_memorial, 20),
        ("daqing-museum", draw_daqing_museum, 56),
        ("daqing-olympic-stadium", draw_daqing_olympic_stadium, 94),
        ("daqing-oil-field-monument", draw_daqing_oil_field_monument, 130),
        ("daqing-radio-tv-tower", draw_daqing_radio_tv_tower, 162),
    ]
}
