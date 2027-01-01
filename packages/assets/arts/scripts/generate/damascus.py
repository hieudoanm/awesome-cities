"""Bespoke landmark portraits for Damascus — one file per city so parallel
authoring never contends over the monolith.
"""

from generate.landmark_kit import GOLD, INK, rgb


CITY_ID = "damascus"


def draw_umayyad_mosque(c, x, base):
    """Umayyad Mosque: the great mosque of damascus — the vast courtyard
    sanctuary with three ancient minarets: the octagonal minaret of the
    bride, the minaret of jesus — the dome of the treasury on columns,
    the golden dome of the eagle."""
    stone = rgb(228, 216, 190)
    dark = rgb(182, 170, 146)
    gold = rgb(212, 180, 92)
    width = 20
    x0 = x - width // 2
    # the vast prayer hall — long low sanctuary mass
    c.fill_rect(x0, base - 5, x0 + width, base, stone)
    c.line(x0, base - 5, x0 + width, base - 5, dark)
    # arched windows along the hall
    for wx in range(x0 + 2, x0 + width - 1, 3):
        c.fill_rect(wx, base - 3, wx, base - 1, INK)
    # the dome of the eagle — the golden central dome
    c.fill_rect(x - 1, base - 7, x + 1, base - 5, stone)
    c.fill_ellipse(x, base - 7, 2, 2, gold)
    c.line(x, base - 9, x, base - 11, GOLD)
    # the octagonal minaret of the bride — square-shafted, octagon crown
    tx = x0 - 2
    c.fill_rect(tx, base - 14, tx + 2, base, stone)
    c.line(tx, base - 14, tx, base, dark)
    c.fill_poly([(tx - 1, base - 14), (tx, base - 16), (tx + 1, base - 17), (tx + 2, base - 16), (tx + 3, base - 14)], stone)
    c.line(tx + 1, base - 17, tx + 1, base - 19, GOLD)
    # the square minaret of jesus — the tall southern shaft
    tx2 = x0 + width + 1
    c.fill_rect(tx2, base - 16, tx2 + 1, base, stone)
    c.fill_rect(tx2 - 1, base - 12, tx2 + 2, base - 11, dark)
    c.fill_poly([(tx2 - 1, base - 16), (tx2, base - 18), (tx2 + 2, base - 16)], rgb(100, 104, 112))


def draw_saladin_mausoleum(c, x, base):
    """Saladin Mausoleum: the tomb of saladin — the small domed shrine
    with its ribbed white cupola and red tiled companion dome, set in
    the rose garden beside the umayyad."""
    white = rgb(240, 238, 232)
    dark = rgb(194, 192, 186)
    lead = rgb(110, 116, 124)
    # small shrine mass
    c.fill_rect(x - 4, base - 5, x + 4, base, white)
    c.line(x - 4, base - 5, x + 4, base - 5, dark)
    # the ribbed white cupola — fluted dome crown
    c.fill_rect(x - 1, base - 7, x + 1, base - 5, white)
    c.fill_ellipse(x, base - 7, 2, 2, white)
    for rx in range(x - 1, x + 2):
        c.line(rx, base - 7, rx, base - 9, dark)
    c.line(x, base - 9, x, base - 11, GOLD)
    # small dome companion — the tiled second cupola
    c.fill_ellipse(x - 3, base - 5, 1, 1, lead)
    c.fill_ellipse(x + 3, base - 5, 1, 1, lead)


def draw_damascus_citadel(c, x, base):
    """Damascus Citadel: the ayyubid fortress — massive stone walls,
    drum towers at the corners, crenellated curtain — besieged never
    taken."""
    stone = rgb(212, 196, 166)
    dark = rgb(170, 156, 128)
    width = 16
    x0 = x - width // 2
    c.fill_rect(x0, base - 6, x0 + width, base, stone)
    c.line(x0, base - 6, x0 + width, base - 6, dark)
    for cx in range(x0 + 1, x0 + width, 2):
        c.set(cx, base - 7, stone)
    # drum towers at the corners
    for tx in (x0 - 1, x0 + width - 2):
        c.fill_rect(tx, base - 9, tx + 2, base, stone)
        c.fill_ellipse(tx + 1, base - 9, 1, 1, stone)
        c.line(tx, base - 9, tx, base, dark)
        for cx in range(tx, tx + 3, 2):
            c.set(cx, base - 10, stone)
    # deep gate void
    c.fill_rect(x - 1, base - 3, x + 1, base, INK)


def draw_bab_touma(c, x, base):
    """Bab Touma — the Gate of Thomas: the roman arch into the christian
    quarter — the ancient arched portal of straight street, flanked by
    the wall."""
    stone = rgb(220, 206, 178)
    dark = rgb(176, 162, 136)
    # flanking wall masses
    c.fill_rect(x - 6, base - 6, x - 2, base, stone)
    c.fill_rect(x + 2, base - 6, x + 6, base, stone)
    c.line(x - 6, base - 6, x - 2, base - 6, dark)
    c.line(x + 2, base - 6, x + 6, base - 6, dark)
    # crenellation
    for cx in (x - 6, x - 4, x + 4, x + 6):
        c.set(cx - 1, base - 7, stone)
    # the arch bridging over
    c.fill_rect(x - 2, base - 6, x + 2, base - 5, stone)
    c.line(x - 2, base - 6, x + 2, base - 6, dark)
    # the roman arch void
    c.fill_rect(x - 1, base - 4, x + 1, base, INK)
    c.set(x - 1, base - 5, INK)
    c.set(x + 1, base - 5, INK)


def draw_abbasiyyin_stadium(c, x, base):
    """Abbasiyyin Stadium: the damascus bowl — continuous ring, sweeping
    white cantilevered roof."""
    white = rgb(228, 230, 232)
    dark = rgb(182, 186, 192)
    width = 26
    x0 = x - width // 2
    c.fill_rect(x0 + 2, base - 5, x0 + width - 2, base, rgb(96, 102, 112))
    c.fill_rect(x0 + 3, base - 4, x0 + width - 3, base, white)
    c.line(x0 + 3, base - 2, x0 + width - 3, base - 2, dark)
    c.fill_ellipse(x, base - 8, width // 2 - 1, 2, white)
    c.line(x0 + 2, base - 8, x0 + width - 2, base - 8, dark)


LANDMARKS = [
    ("umayyad-mosque", draw_umayyad_mosque, 20),
    ("saladin-mausoleum", draw_saladin_mausoleum, 56),
    ("damascus-citadel", draw_damascus_citadel, 94),
    ("bab-touma-gate", draw_bab_touma, 130),
    ("abbasiyyin-stadium", draw_abbasiyyin_stadium, 162),
]
