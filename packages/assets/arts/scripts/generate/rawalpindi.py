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
    """Rawalpindi Cricket Stadium: the low open Pindi cricket bowl —
    shallow concrete terraces, green outfield rim, tall slim floodlights."""
    concrete = rgb(196, 190, 178)
    dark = rgb(118, 122, 126)
    seat = rgb(72, 126, 86)
    shell = rgb(232, 230, 220)
    width = 27
    x0 = x - width // 2
    c.fill_rect(x0 + 1, base - 4, x0 + width - 1, base, concrete)
    c.fill_rect(x0 + 3, base - 6, x0 + width - 3, base - 4, seat)
    c.line(x0 + 2, base - 2, x0 + width - 2, base - 2, dark)
    # cricket ground's low profile: only a small central press-box canopy
    c.fill_rect(x - 4, base - 9, x + 4, base - 8, shell)
    c.line(x - 4, base - 9, x + 4, base - 9, dark)
    c.line(x - 3, base - 8, x - 3, base - 6, dark)
    c.line(x + 3, base - 8, x + 3, base - 6, dark)
    # unusually prominent slender floodlight masts
    for fx in (x0 - 1, x0 + width + 1):
        c.line(fx, base, fx, base - 15, dark)
        c.fill_rect(fx - 1, base - 17, fx + 1, base - 15, shell)
        c.line(fx - 1, base - 16, fx + 1, base - 16, rgb(228, 214, 120))


def draw_st_pauls(c, x, base):
    """St Paul's Church Rawalpindi: the presbyterian garrison church —
    grey masonry nave, steep pink roof, small conical corner turret."""
    grey = rgb(154, 154, 148)
    dark = rgb(112, 112, 108)
    pink = rgb(184, 104, 82)
    c.fill_rect(x - 8, base - 6, x + 5, base, grey)
    c.fill_poly([(x - 8, base - 6), (x - 1, base - 11), (x + 5, base - 6)], pink)
    # long lancet windows, including the stained-glass rhythm
    for wx in range(x - 6, x + 4, 3):
        c.fill_rect(wx, base - 4, wx, base - 2, rgb(64, 96, 126))
        c.set(wx, base - 5, INK)
    # compact corner bell turret with conical cap
    tx = x + 7
    c.fill_rect(tx - 1, base - 10, tx + 1, base, grey)
    c.fill_rect(tx, base - 7, tx, base - 5, INK)
    c.fill_poly([(tx - 2, base - 10), (tx, base - 14), (tx + 2, base - 10)], pink)
    c.line(tx, base - 14, tx, base - 16, GOLD)
    c.fill_rect(x - 1, base - 3, x + 1, base, rgb(64, 48, 34))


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
