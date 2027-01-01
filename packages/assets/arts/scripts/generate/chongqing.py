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
    """Chongqing Grand Theatre: grand theatre — sweeping curved shell form."""
    grand_theatre(c, x, base, 18)


def draw_hongya_cave_stilt_houses(c, x, base):
    """Hongya Cave: chongqing's stilt-house stack — eleven floors of timber
    diaojiaolou climbing the riverside cliff, lantern-lit."""
    stilt_houses(c, x, base, 17)


def draw_chaotianmen_gate(c, x, base):
    """Chaotianmen Gate: chongqing's river-confluence gate — red wall and arched
    opening facing the two rivers, rebuilt gatehouse above."""
    city_wall(c, x, base, 15, 6)


def draw_chongqing_olympic_stadium(c, x, base):
    """Chongqing Olympic Stadium: modern stadium ring — concrete tiers, roof shell,
    floodlight pylons."""
    stadium_bowl(c, x, base, 27, "partial")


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
