"""Bespoke landmark portraits for Banjul — one file per city so parallel
authoring never contends over the monolith.
"""

from generate.landmark_kit import GOLD, INK, paint_dome, rgb


CITY_ID = "banjul"


def draw_arch_22(c, x, base):
    """Arch 22: the triumphal arch over the banjul highway — tall central
    arch flanked by columns, the viewing gallery in the attic."""
    cream = rgb(230, 218, 192)
    dark = rgb(186, 172, 146)
    # tall central arch mass
    c.fill_rect(x - 4, base - 12, x + 4, base, cream)
    # the arch opening — tall and narrow
    c.fill_rect(x - 1, base - 6, x + 1, base, rgb(72, 58, 44))
    c.fill_circle(x, base - 6, 1, rgb(72, 58, 44))
    # flanking columns — free-standing pairs
    for cx in (x - 7, x + 6):
        c.fill_rect(cx, base - 10, cx + 1, base, cream)
        c.line(cx, base - 10, cx, base, dark)
    # attic with viewing gallery — the balustraded top
    c.fill_rect(x - 5, base - 14, x + 5, base - 12, cream)
    c.line(x - 5, base - 14, x + 5, base - 14, dark)
    for bx in range(x - 4, x + 5, 2):
        c.set(bx, base - 15, cream)


def draw_king_fahad(c, x, base):
    """King Fahad Mosque: the grand white mosque — large central dome,
    twin tall minarets, wide arcaded courtyard front."""
    white = rgb(240, 238, 232)
    dark = rgb(194, 192, 186)
    green = rgb(66, 124, 92)
    c.fill_rect(x - 9, base - 5, x + 9, base, white)
    for ax in range(x - 7, x + 8, 3):
        c.fill_rect(ax, base - 3, ax + 1, base, rgb(84, 72, 58))
    paint_dome(c, x, base - 5, 4, white, dark)
    c.line(x, base - 9, x, base - 11, GOLD)
    for tx in (x - 11, x + 10):
        c.fill_rect(tx, base - 14, tx + 1, base, white)
        c.fill_rect(tx - 1, base - 10, tx + 2, base - 9, dark)
        c.fill_poly([(tx - 1, base - 14), (tx, base - 17), (tx + 2, base - 14)], green)
        c.line(tx, base - 17, tx, base - 19, GOLD)


def draw_st_josephs_banjul(c, x, base):
    """St Joseph's Cathedral, Banjul: the white mission cathedral —
    twin small towers, arched windows, simple gable."""
    white = rgb(238, 236, 230)
    dark = rgb(192, 190, 184)
    slate = rgb(100, 104, 112)
    # twin small towers
    for tx in (x - 7, x + 4):
        c.fill_rect(tx, base - 10, tx + 3, base, white)
        c.line(tx, base - 10, tx, base, dark)
        c.fill_rect(tx + 1, base - 8, tx + 2, base - 6, INK)
        c.fill_poly([(tx - 1, base - 10), (tx + 1, base - 13), (tx + 4, base - 10)], slate)
    # facade
    c.fill_rect(x - 4, base - 8, x + 4, base, white)
    c.fill_poly([(x - 4, base - 8), (x, base - 11), (x + 4, base - 8)], slate)
    c.fill_circle(x, base - 5, 1, rgb(100, 130, 168))
    c.fill_rect(x - 1, base - 2, x + 1, base, rgb(70, 58, 44))


def draw_independence_stadium(c, x, base):
    """Independence Stadium, Bakau: low open terraces painted in the
    Gambian national colours, with a small roof over the main stand."""
    concrete = rgb(196, 192, 182)
    dark = rgb(144, 140, 132)
    width = 26
    x0 = x - width // 2
    c.fill_rect(x0 + 2, base - 5, x0 + width - 2, base, concrete)
    # green-blue-red painted terrace bands
    c.line(x0 + 3, base - 4, x0 + width - 3, base - 4, rgb(40, 132, 78))
    c.line(x0 + 3, base - 3, x0 + width - 3, base - 3, rgb(45, 96, 158))
    c.line(x0 + 3, base - 2, x0 + width - 3, base - 2, rgb(184, 48, 48))
    # small central roof and its two supporting columns
    c.fill_rect(x - 6, base - 8, x + 6, base - 7, rgb(228, 224, 214))
    c.line(x - 6, base - 8, x + 6, base - 8, dark)
    c.line(x - 4, base - 7, x - 4, base - 5, dark)
    c.line(x + 4, base - 7, x + 4, base - 5, dark)


def draw_albert_market(c, x, base):
    """Albert Market gate: the colonial market entrance — arched gateway
    with the clock pediment, cream plaster."""
    cream = rgb(232, 222, 198)
    dark = rgb(188, 176, 152)
    width = 16
    x0 = x - width // 2
    # gate mass
    c.fill_rect(x0, base - 8, x0 + width, base, cream)
    # market hall openings either side of the arch
    for ax in (x0 + 2, x0 + width - 4):
        c.fill_rect(ax, base - 4, ax + 1, base, rgb(74, 60, 46))
    # central arch
    c.fill_rect(x - 1, base - 5, x + 1, base, rgb(74, 60, 46))
    c.fill_circle(x, base - 5, 1, rgb(74, 60, 46))
    # clock pediment
    c.fill_poly([(x - 3, base - 8), (x, base - 11), (x + 3, base - 8)], cream)
    c.fill_circle(x, base - 8, 1, rgb(248, 244, 232))
    c.set(x, base - 8, INK)
    c.line(x - 3, base - 8, x, base - 11, dark)


LANDMARKS = [
    ("arch-22", draw_arch_22, 20),
    ("king-fahad-mosque", draw_king_fahad, 56),
    ("st-joseph-cathedral-banjul", draw_st_josephs_banjul, 94),
    ("independence-stadium-gambia", draw_independence_stadium, 130),
    ("albert-market-gate", draw_albert_market, 162),
]
