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
    """Abbasiyyin Stadium: Damascus's austere 1976 national ground — a massive
    open concrete oval with repeated exterior bays and no continuous roof."""
    concrete = rgb(184, 174, 152)
    dark = rgb(122, 112, 96)
    seat = rgb(82, 104, 132)
    grass = rgb(66, 126, 72)
    c.fill_ellipse(x, base - 4, 14, 5, concrete)
    c.fill_ellipse(x, base - 4, 11, 3, dark)
    c.fill_ellipse(x, base - 4, 9, 2, seat)
    c.fill_ellipse(x, base - 4, 6, 1, grass)
    for px in range(x - 12, x + 13, 3):
        c.line(px, base - 5, px, base, dark)
    c.line(x - 13, base - 6, x + 13, base - 6, concrete)
    c.fill_rect(x - 5, base - 8, x + 5, base - 7, concrete)
    for px in (x - 14, x + 14):
        c.line(px, base, px, base - 11, dark)
        c.fill_rect(px - 1, base - 12, px + 1, base - 11, rgb(224, 220, 198))

LANDMARKS = [
    ("umayyad-mosque", draw_umayyad_mosque, 20),
    ("saladin-mausoleum", draw_saladin_mausoleum, 56),
    ("damascus-citadel", draw_damascus_citadel, 94),
    ("bab-touma-gate", draw_bab_touma, 130),
    ("abbasiyyin-stadium", draw_abbasiyyin_stadium, 162),
]
