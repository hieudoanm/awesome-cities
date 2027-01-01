"""Bespoke landmark portraits for Rawalpindi — one file per city so parallel
authoring never contends over the monolith.
"""

from generate.landmark_kit import GOLD, INK, rgb


CITY_ID = "rawalpindi"


def draw_ayub_monument(c, x, base):
    """Ayub National Park Monument: the park memorial — white obelisk
    on its stepped plinth amid the lake gardens."""
    white = rgb(238, 236, 230)
    dark = rgb(192, 190, 184)
    # stepped plinth
    c.fill_rect(x - 3, base - 1, x + 3, base, white)
    c.fill_rect(x - 2, base - 2, x + 2, base - 1, white)
    c.line(x - 3, base - 1, x + 3, base - 1, dark)
    # the obelisk — tapering four-sided shaft
    c.fill_poly([(x - 1, base - 2), (x, base - 11), (x + 1, base - 2)], white)
    c.line(x - 1, base - 2, x, base - 11, dark)
    c.line(x, base - 11, x + 1, base - 2, dark)
    c.line(x, base - 11, x, base - 13, GOLD)


def draw_rawalpindi_cricket(c, x, base):
    """Rawalpindi Cricket Stadium: the pindi bowl — continuous ring,
    sweeping cantilevered roof."""
    white = rgb(228, 230, 232)
    dark = rgb(182, 186, 192)
    width = 26
    x0 = x - width // 2
    c.fill_rect(x0 + 2, base - 5, x0 + width - 2, base, rgb(96, 102, 112))
    c.fill_rect(x0 + 3, base - 4, x0 + width - 3, base, white)
    c.line(x0 + 3, base - 2, x0 + width - 3, base - 2, dark)
    c.fill_ellipse(x, base - 8, width // 2 - 1, 2, white)
    c.line(x0 + 2, base - 8, x0 + width - 2, base - 8, dark)


def draw_st_pauls(c, x, base):
    """St Paul's Church Rawalpindi: the garrison church of the raj —
    red brick nave, lancet windows, small bell tower."""
    brick = rgb(186, 112, 70)
    dark = rgb(148, 84, 50)
    c.fill_rect(x - 5, base - 5, x + 2, base, brick)
    c.line(x - 5, base - 5, x + 2, base - 5, dark)
    c.fill_poly([(x - 5, base - 5), (x - 2, base - 8), (x + 2, base - 5)], rgb(150, 92, 62))
    for wx in (x - 3, x):
        c.fill_rect(wx, base - 3, wx, base - 1, INK)
        c.set(wx, base - 4, INK)
    # small bell tower
    tx = x + 3
    c.fill_rect(tx, base - 9, tx + 2, base, brick)
    c.line(tx, base - 9, tx, base, dark)
    c.fill_rect(tx - 1, base - 7, tx + 3, base - 6, dark)
    c.fill_poly([(tx - 1, base - 9), (tx + 1, base - 11), (tx + 3, base - 9)], rgb(100, 104, 112))
    c.line(tx + 1, base - 11, tx + 1, base - 13, GOLD)


def draw_rawalpindi_station(c, x, base):
    """Rawalpindi Railway Station: the victorian terminus — long
    platform mass, arched openings, clock gable, the grand trunk
    road's iron artery."""
    cream = rgb(230, 220, 198)
    dark = rgb(184, 174, 154)
    terra = rgb(168, 98, 66)
    width = 18
    x0 = x - width // 2
    c.fill_rect(x0, base - 5, x0 + width, base, cream)
    c.line(x0, base - 5, x0 + width, base - 5, dark)
    # arched openings row
    for wx in range(x0 + 1, x0 + width - 1, 3):
        c.fill_rect(wx, base - 3, wx, base - 1, INK)
        c.set(wx, base - 4, INK)
    # hipped roof
    c.fill_poly([(x0 - 1, base - 5), (x0 + 3, base - 8), (x0 + width - 3, base - 8), (x0 + width + 1, base - 5)], terra)
    # clock gable at center
    c.fill_rect(x - 1, base - 9, x + 1, base - 8, cream)
    c.fill_circle(x, base - 9, 0, INK)
    c.line(x - 1, base - 10, x + 1, base - 10, dark)


def draw_sarafa_gate(c, x, base):
    """Sarafa Bazaar Gate: the goldsmiths' bazaar portal — arched brick
    gateway into the old city's glittering lane."""
    brick = rgb(190, 122, 76)
    dark = rgb(152, 90, 52)
    gold = rgb(212, 180, 92)
    c.fill_rect(x - 4, base - 6, x - 1, base, brick)
    c.fill_rect(x + 1, base - 6, x + 4, base, brick)
    c.fill_rect(x - 1, base - 6, x + 1, base - 5, brick)
    c.line(x - 4, base - 6, x + 4, base - 6, dark)
    for cx in (x - 4, x - 2, x + 2, x + 4):
        c.set(cx - 1, base - 7, brick)
    c.fill_rect(x - 1, base - 4, x + 1, base, INK)
    c.set(x - 1, base - 5, INK)
    c.set(x + 1, base - 5, INK)
    # goldsmith gleam inside the lane
    c.set(x - 1, base - 2, gold)
    c.set(x + 1, base - 1, gold)


def draw_army_museum(c, x, base):
    """Army Museum Rawalpindi: the military heritage hall — modern
    mass, deep entrance, flat canopy."""
    stone = rgb(198, 190, 174)
    dark = rgb(158, 150, 136)
    width = 16
    x0 = x - width // 2
    c.fill_rect(x0, base - 5, x0 + width, base, stone)
    c.line(x0, base - 5, x0 + width, base - 5, dark)
    c.fill_rect(x - 1, base - 3, x + 1, base, INK)
    for wx in range(x0 + 2, x0 + width - 2, 4):
        c.fill_rect(wx, base - 3, wx, base - 1, INK)
    c.fill_rect(x0 - 1, base - 6, x0 + width + 1, base - 5, stone)
    c.line(x0 - 1, base - 6, x0 + width + 1, base - 6, dark)


LANDMARKS = [
    ("ayub-national-park-monument", draw_ayub_monument, 15),
    ("rawalpindi-cricket-stadium", draw_rawalpindi_cricket, 45),
    ("st-paul-s-church-rawalpindi", draw_st_pauls, 75),
    ("railway-station-rawalpindi", draw_rawalpindi_station, 105),
    ("sarafa-bazaar-gate", draw_sarafa_gate, 135),
    ("army-museum-rawalpindi", draw_army_museum, 165),
]
