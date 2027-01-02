"""Bespoke landmark portraits for South Tangerang."""

from generate.landmark_kit import rgb
from generate.europe_kit import cathedral, mosque, stadium
from generate.southeast_asia_kit import colonial_block, government_hall

CITY_ID = "south-tangerang"


def draw_stadium(c, x, base):
    """South Tangerang Stadium: compact municipal football ground — one low
    rectangular grandstand, red seats and simple training-ground openness."""
    concrete = rgb(172, 170, 156)
    dark = rgb(104, 104, 96)
    red = rgb(168, 58, 44)
    grass = rgb(62, 132, 72)
    roof = rgb(220, 218, 208)
    c.fill_rect(x - 13, base - 4, x + 13, base, grass)
    c.fill_rect(x - 10, base - 6, x + 10, base - 2, concrete)
    c.line(x - 10, base - 4, x + 10, base - 4, red)
    c.fill_rect(x - 6, base - 9, x + 6, base - 6, concrete)
    c.fill_poly([(x - 8, base - 9), (x, base - 11), (x + 8, base - 9), (x + 6, base - 8), (x - 6, base - 8)], roof)
    c.line(x - 8, base - 9, x + 8, base - 9, dark)
    for px in (x - 12, x + 12):
        c.line(px, base, px, base - 8, dark)
        c.set(px, base - 9, rgb(232, 230, 208))


def draw_grand_mosque(c, x, base):
    """South Tangerang Grand Mosque: the contemporary Bintaro mosque type —
    dark geometric lattice facade, broad low prayer hall, gold dome and slim minaret."""
    charcoal = rgb(78, 88, 84)
    lattice = rgb(132, 146, 136)
    cream = rgb(218, 210, 188)
    gold = rgb(212, 168, 64)
    dark = rgb(44, 52, 50)
    c.fill_rect(x - 9, base - 6, x + 7, base, charcoal)
    for px in range(x - 8, x + 7, 3):
        c.line(px, base - 6, px + 2, base, lattice)
        c.line(px + 2, base - 6, px, base, lattice)
    c.fill_rect(x - 3, base - 8, x + 3, base - 6, cream)
    c.fill_ellipse(x, base - 8, 4, 3, gold)
    c.line(x, base - 11, x, base - 13, gold)
    c.fill_rect(x + 8, base - 14, x + 10, base, cream)
    c.fill_rect(x + 7, base - 10, x + 11, base - 9, dark)
    c.fill_poly([(x + 7, base - 14), (x + 9, base - 17), (x + 11, base - 14)], gold)


def draw_church(c, x, base):
    """South Tangerang Church: a modern Indonesian parish church — steep A-frame
    nave, warm brick side walls and a slim detached cross tower."""
    brick = rgb(168, 92, 58)
    dark = rgb(112, 62, 42)
    roof = rgb(82, 86, 82)
    glass = rgb(72, 126, 156)
    gold = rgb(228, 175, 55)
    c.fill_rect(x - 6, base - 5, x + 5, base, brick)
    c.fill_poly([(x - 7, base - 5), (x - 1, base - 12), (x + 6, base - 5)], roof)
    c.line(x - 1, base - 12, x - 1, base - 5, rgb(214, 214, 204))
    c.fill_rect(x - 1, base - 3, x + 1, base, dark)
    c.fill_rect(x + 6, base - 9, x + 8, base, brick)
    c.line(x + 7, base - 9, x + 7, base - 14, gold)
    c.line(x + 6, base - 13, x + 8, base - 13, gold)
    c.fill_rect(x - 3, base - 4, x - 2, base - 2, glass)


def draw_city_hall(c, x, base):
    """South Tangerang City Hall: modern horizontal municipal slab with flag."""
    government_hall(c, x, base, rgb(184, 180, 158), width=28)


def draw_museum(c, x, base):
    """South Tangerang Museum: low civic museum block with central pediment."""
    colonial_block(c, x, base, rgb(202, 188, 158), width=27, height=8)


BESPOKE = {
    CITY_ID: [
        ("south-tangerang-stadium", draw_stadium, 20),
        ("south-tangerang-grand-mosque", draw_grand_mosque, 56),
        ("south-tangerang-church", draw_church, 94),
        ("south-tangerang-city-hall", draw_city_hall, 128),
        ("south-tangerang-museum", draw_museum, 162),
    ]
}
