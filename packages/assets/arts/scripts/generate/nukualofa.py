"""Bespoke landmark portraits for Nukualofa — one file per city so parallel
authoring never contends over the monolith.
"""

from generate.landmark_kit import GOLD, INK, rgb


CITY_ID = "nukualofa"


def draw_royal_palace(c, x, base):
    """Royal Palace of Tonga: the white timber Victorian — deep two-storey
    verandas wrapping the prefabricated wooden palace, red roof with
    gabled dormers over the sea lawn."""
    white = rgb(240, 238, 230)
    dark = rgb(196, 194, 186)
    roof = rgb(158, 74, 56)
    width = 24
    x0 = x - width // 2
    # two-storey body
    c.fill_rect(x0, base - 10, x0 + width, base, white)
    # wrap-around verandas — double colonnade rhythm
    for px in range(x0 + 1, x0 + width, 2):
        c.line(px, base - 4, px, base, dark)
        c.line(px, base - 8, px, base - 6, dark)
    c.line(x0, base - 5, x0 + width, base - 5, dark)
    # red roof with central gable dormer
    c.fill_poly([(x0 - 1, base - 10), (x0 + 2, base - 13), (x0 + width - 2, base - 13), (x0 + width + 1, base - 10)], roof)
    c.fill_poly([(x - 3, base - 13), (x, base - 16), (x + 3, base - 13)], roof)
    c.fill_rect(x - 1, base - 13, x + 1, base - 11, white)


def draw_centenary_church(c, x, base):
    """Centenary Church of Tonga: the great white Wesleyan edifice —
    broad gabled front, tall square corner tower with pinnacles,
    round-arched openings."""
    white = rgb(238, 236, 228)
    dark = rgb(192, 190, 182)
    slate = rgb(100, 104, 112)
    # broad gabled body
    c.fill_rect(x - 9, base - 8, x + 5, base, white)
    c.fill_poly([(x - 9, base - 8), (x - 2, base - 14), (x + 5, base - 8)], slate)
    c.line(x - 9, base - 8, x - 2, base - 14, dark)
    # round-arched windows
    for wx in range(x - 7, x + 4, 3):
        c.line(wx, base - 2, wx, base - 5, INK)
    # tall square corner tower with pinnacles
    tx = x + 7
    c.fill_rect(tx - 2, base - 15, tx + 2, base, white)
    c.line(tx - 2, base - 15, tx - 2, base, dark)
    c.line(tx + 2, base - 15, tx + 2, base, dark)
    c.fill_rect(tx - 1, base - 12, tx + 1, base - 9, INK)
    # pinnacle caps — four small points
    for px in (tx - 2, tx + 2):
        c.fill_poly([(px - 1, base - 15), (px, base - 18), (px + 1, base - 15)], slate)
    c.line(tx, base - 15, tx, base - 17, GOLD)


def draw_teufaiva(c, x, base):
    """Teufaiva Sport Stadium: the national ground — simple covered
    grandstand mid-field, open terracing either side."""
    concrete = rgb(202, 200, 194)
    dark = rgb(162, 160, 154)
    width = 26
    x0 = x - width // 2
    # open terracing — grass-concrete steps
    c.fill_rect(x0, base - 2, x0 + width, base, rgb(112, 150, 100))
    c.fill_rect(x0 + 2, base - 3, x0 + width - 2, base - 2, concrete)
    # central covered grandstand
    c.fill_rect(x - 6, base - 5, x + 6, base - 3, concrete)
    c.fill_rect(x - 7, base - 7, x + 7, base - 6, concrete)
    c.line(x - 7, base - 7, x + 7, base - 7, dark)


def draw_st_anthony_basilica(c, x, base):
    """Basilica of St Anthony of Padua: the coral-white basilica — twin
    square towers with cross-crowned cupolas, balustraded facade."""
    white = rgb(236, 230, 216)
    dark = rgb(190, 184, 170)
    slate = rgb(102, 106, 114)
    # balustraded facade
    c.fill_rect(x - 8, base - 8, x + 8, base, white)
    for wx in range(x - 6, x + 7, 3):
        c.line(wx, base - 2, wx, base - 5, INK)
    # balustrade — the dotted parapet
    for bx in range(x - 8, x + 9, 2):
        c.set(bx, base - 9, white)
    c.line(x - 8, base - 8, x + 8, base - 8, dark)
    # twin towers with cupolas
    for tx in (x - 8, x + 5):
        c.fill_rect(tx, base - 13, tx + 3, base - 8, white)
        c.fill_ellipse(tx + 1, base - 13, 2, 2, slate)
        c.line(tx + 1, base - 15, tx + 1, base - 17, GOLD)
    # pediment
    c.fill_poly([(x - 5, base - 8), (x, base - 12), (x + 5, base - 8)], slate)


def draw_royal_tombs(c, x, base):
    """Royal Tombs of Tonga — Mala'ekula: the walled sacred enclosure,
    whitewashed wall with gates, small gabled tomb chapels inside."""
    white = rgb(234, 232, 224)
    dark = rgb(188, 186, 178)
    slate = rgb(100, 104, 112)
    width = 24
    x0 = x - width // 2
    # the perimeter wall
    c.fill_rect(x0, base - 2, x0 + width, base, white)
    c.line(x0, base - 2, x0 + width, base - 2, dark)
    # gate posts
    c.fill_rect(x - 2, base - 3, x - 1, base, white)
    c.fill_rect(x + 1, base - 3, x + 2, base, white)
    # tomb chapels inside — small gabled houses rising behind the wall
    for cx, cw in ((x - 8, 5), (x + 3, 5)):
        c.fill_rect(cx, base - 6, cx + cw, base - 2, white)
        c.fill_poly([(cx, base - 6), (cx + 2, base - 9), (cx + cw, base - 6)], slate)
        c.line(cx + 2, base - 9, cx + 2, base - 10, GOLD)


LANDMARKS = [
    ("royal-palace-tonga", draw_royal_palace, 20),
    ("centenary-church-of-tonga", draw_centenary_church, 56),
    ("teufaiva-sport-stadium", draw_teufaiva, 94),
    ("basilica-of-st-anthony-of-padua", draw_st_anthony_basilica, 130),
    ("royal-tombs-of-tonga", draw_royal_tombs, 162),
]
