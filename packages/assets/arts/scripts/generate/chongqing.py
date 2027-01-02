"""Bespoke landmark portraits for chongqing — registered into
BESPOKE_LANDMARKS by the loader at the end of generate_capitals.py.
"""

from _ealib import (
    GOLD,
    INK,
    city_wall,
    grand_theatre,
    rgb,
    shade,
    stadium_bowl,
    stilt_houses,
)


def draw_chongqing_grand_theatre(c, x, base):
    """Chongqing Grand Theatre: the riverside cultural ship — overlapping
    silver glass shells ending in a sharp upcurved prow."""
    shell = rgb(168, 188, 198)
    pale = rgb(218, 228, 230)
    dark = rgb(78, 104, 118)
    glass = rgb(92, 142, 166)
    c.fill_poly([(x - 12, base), (x - 8, base - 10), (x + 6, base - 13), (x + 12, base - 6), (x + 8, base)], shell)
    c.fill_poly([(x - 8, base), (x - 2, base - 15), (x + 10, base - 11), (x + 13, base - 3), (x + 8, base)], pale)
    c.line(x - 2, base - 15, x + 3, base, dark)
    for px in range(x - 7, x + 8, 4):
        c.line(px, base - 2, px + 4, base - 8, glass)
    c.line(x + 10, base - 10, x + 14, base - 13, dark)

def draw_hongya_cave_stilt_houses(c, x, base):
    """Hongya Cave: chongqing's stilt-house stack — eleven floors of timber
    diaojiaolou climbing the riverside cliff, lantern-lit."""
    stilt_houses(c, x, base, 17)


def draw_chaotianmen_gate(c, x, base):
    """Chaotianmen Gate: red gatehouse at the river peninsula, facing the
    meeting of the Yangtze and Jialing waters."""
    red = rgb(158, 54, 42)
    roof = rgb(72, 70, 66)
    gold = rgb(216, 178, 74)
    water1 = rgb(74, 126, 164)
    water2 = rgb(96, 152, 154)
    # forked rivers below the point
    c.fill_poly([(x - 15, base), (x - 2, base - 2), (x, base)], water1)
    c.fill_poly([(x + 15, base), (x + 2, base - 2), (x, base)], water2)
    c.fill_rect(x - 8, base - 8, x + 8, base - 2, red)
    c.fill_rect(x - 3, base - 7, x + 3, base - 2, rgb(32, 28, 26))
    c.fill_rect(x - 10, base - 10, x + 10, base - 8, gold)
    c.fill_poly([(x - 12, base - 10), (x, base - 15), (x + 12, base - 10)], roof)
    c.set(x - 12, base - 11, roof)
    c.set(x + 12, base - 11, roof)
    c.line(x, base - 15, x, base - 18, gold)

def draw_chongqing_olympic_stadium(c, x, base):
    """Chongqing Olympic Sports Center: broad open bowl with red seating and
    a scalloped white roof set against the mountain city."""
    concrete = rgb(176, 176, 168)
    white = rgb(232, 232, 222)
    red = rgb(164, 58, 48)
    green = rgb(62, 132, 76)
    hill = rgb(82, 116, 84)
    c.fill_poly([(x - 14, base - 8), (x - 8, base - 12), (x - 1, base - 8)], hill)
    c.fill_poly([(x + 2, base - 8), (x + 9, base - 13), (x + 14, base - 8)], hill)
    c.fill_ellipse(x, base - 4, 14, 6, concrete)
    c.fill_ellipse(x, base - 5, 11, 4, red)
    c.fill_ellipse(x, base - 5, 7, 2, green)
    c.fill_rect(x - 7, base - 5, x + 7, base - 3, green)
    for px in range(x - 11, x + 12, 5):
        c.fill_poly([(px, base - 8), (px + 2, base - 12), (px + 4, base - 8)], white)

def draw_jiefangbei_monument(c, x, base):
    """Jiefangbei: chongqing's liberation monument — the octagonal clock tower
    rising over the pedestrian crossing of the peninsula."""
    stone = rgb(210, 200, 184)
    dark = rgb(168, 158, 142)
    c.fill_rect(x - 3, base - 2, x + 3, base, shade(stone, 0.9))
    c.fill_rect(x - 2, base - 10, x + 2, base - 2, stone)
    for wy in range(base - 8, base - 3, 2):
        c.line(x - 2, wy, x + 2, wy, dark)
    # clock face + crown cap
    c.fill_circle(x, base - 11, 1, INK)
    c.fill_poly(
        [(x - 3, base - 12), (x, base - 14), (x + 3, base - 12)],
        dark,
    )
    c.set(x, base - 15, GOLD)


BESPOKE = {
    "chongqing": [
        ("chongqing-grand-theatre", draw_chongqing_grand_theatre, 20),
        ("hongya-cave-stilt-houses", draw_hongya_cave_stilt_houses, 56),
        ("chaotianmen-gate", draw_chaotianmen_gate, 94),
        ("chongqing-olympic-stadium", draw_chongqing_olympic_stadium, 130),
        ("jiefangbei-monument", draw_jiefangbei_monument, 162),
    ]
}
