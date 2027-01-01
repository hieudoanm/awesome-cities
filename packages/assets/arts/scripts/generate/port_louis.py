"""Bespoke landmark portraits for Port Louis — one file per city so
parallel authoring never contends over the monolith.
"""

from generate.landmark_kit import GOLD, INK, paint_dome, rgb


CITY_ID = "port-louis"


def draw_port_louis_theatre(c, x, base):
    """Port Louis Theatre: the 1822 opera house — one of the oldest in
    the southern hemisphere — white colonnaded facade, pediment."""
    white = rgb(238, 234, 224)
    dark = rgb(192, 188, 178)
    width = 18
    x0 = x - width // 2
    c.fill_rect(x0, base - 8, x0 + width, base, white)
    # colonnaded portico
    for px in range(x0 + 1, x0 + width, 3):
        c.line(px, base - 6, px, base, dark)
    c.fill_rect(x0 - 1, base - 9, x0 + width + 1, base - 8, white)
    c.line(x0 - 1, base - 9, x0 + width + 1, base - 9, dark)
    # pediment
    c.fill_poly([(x - 4, base - 9), (x, base - 12), (x + 4, base - 9)], white)
    c.line(x - 4, base - 9, x, base - 12, dark)
    c.fill_rect(x - 1, base - 4, x + 1, base, INK)


def draw_jummah_mosque(c, x, base):
    """Jummah Mosque, Port Louis: the mauritian islamic jewel — white
    and green indo-islamic mass, ornate small domes, twin minarets."""
    white = rgb(240, 238, 232)
    dark = rgb(194, 192, 186)
    green = rgb(74, 130, 86)
    c.fill_rect(x - 8, base - 6, x + 8, base, white)
    c.line(x - 8, base - 6, x + 8, base - 6, dark)
    # central dome + small flanking domes — indo-islamic silhouette
    paint_dome(c, x, base - 6, 3, green)
    c.fill_ellipse(x - 4, base - 6, 1, 1, green)
    c.fill_ellipse(x + 4, base - 6, 1, 1, green)
    for wx in range(x - 6, x + 7, 3):
        c.fill_rect(wx, base - 4, wx, base - 2, INK)
    for tx in (x - 10, x + 9):
        c.fill_rect(tx, base - 12, tx + 1, base, white)
        c.fill_rect(tx - 1, base - 9, tx + 2, base - 8, dark)
        c.fill_poly([(tx - 1, base - 12), (tx, base - 15), (tx + 2, base - 12)], green)


def draw_st_louis_cathedral_pl(c, x, base):
    """St Louis Cathedral, Port Louis: the cream colonial cathedral —
    twin small towers, gabled nave."""
    cream = rgb(232, 224, 204)
    dark = rgb(186, 178, 158)
    slate = rgb(96, 100, 108)
    for tx in (x - 8, x + 4):
        c.fill_rect(tx, base - 10, tx + 3, base, cream)
        c.line(tx, base - 10, tx, base, dark)
        c.fill_rect(tx + 1, base - 7, tx + 2, base - 5, INK)
        c.fill_poly([(tx - 1, base - 10), (tx + 1, base - 13), (tx + 4, base - 10)], slate)
    c.fill_rect(x - 5, base - 8, x + 4, base, cream)
    c.fill_poly([(x - 5, base - 8), (x, base - 11), (x + 4, base - 8)], slate)
    c.fill_rect(x - 1, base - 2, x + 1, base, rgb(64, 48, 34))


def draw_fort_adelaide(c, x, base):
    """Fort Adelaide — the Citadel: the british hilltop fort — basalt
    ramparts, corner bastions, commanding the harbor."""
    basalt = rgb(120, 112, 104)
    dark = rgb(92, 86, 78)
    # basalt ramparts — dark stone mass
    c.fill_rect(x - 9, base - 5, x + 9, base, basalt)
    c.line(x - 9, base - 5, x + 9, base - 5, dark)
    # corner bastions
    for bx in (x - 9, x + 9):
        c.fill_poly([(bx - 1, base - 5), (bx, base - 7), (bx + 1, base - 5)], basalt)
        c.line(bx - 1, base - 5, bx, base - 7, dark)
    # crenellation
    for cx in range(x - 8, x + 9, 2):
        c.set(cx, base - 6, basalt)
    # small inner barracks block
    c.fill_rect(x - 2, base - 8, x + 2, base - 5, basalt)
    c.line(x - 2, base - 8, x + 2, base - 8, dark)
    # flag
    c.line(x, base - 8, x, base - 12, rgb(110, 110, 110))
    c.fill_rect(x, base - 12, x + 2, base - 11, rgb(200, 60, 50))


def draw_aapravasi_ghat(c, x, base):
    """Aapravasi Ghat: the immigration depot — where indentured labour
    began — long stone colonial hall, hipped roof, UNESCO site."""
    stone = rgb(208, 196, 172)
    dark = rgb(166, 154, 132)
    iron = rgb(148, 128, 100)
    width = 20
    x0 = x - width // 2
    c.fill_rect(x0, base - 6, x0 + width, base, stone)
    for wx in range(x0 + 2, x0 + width - 1, 4):
        c.fill_rect(wx, base - 4, wx + 1, base - 2, rgb(100, 128, 148))
    # entry portico
    c.fill_rect(x - 1, base - 3, x + 1, base, INK)
    c.fill_poly([(x0 - 1, base - 6), (x0 + 3, base - 9), (x0 + width - 3, base - 9), (x0 + width + 1, base - 6)], iron)
    c.line(x0 - 1, base - 6, x0 + 3, base - 9, dark)


LANDMARKS = [
    ("port-louis-theatre", draw_port_louis_theatre, 20),
    ("jummah-mosque", draw_jummah_mosque, 56),
    ("st-louis-cathedral-port-louis", draw_st_louis_cathedral_pl, 94),
    ("fort-adelaide", draw_fort_adelaide, 130),
    ("aapravasi-ghat-museum", draw_aapravasi_ghat, 162),
]
