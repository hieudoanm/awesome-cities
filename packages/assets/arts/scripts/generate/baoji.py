"""Bespoke landmark portraits for baoji — registered into
BESPOKE_LANDMARKS by the loader at the end of generate_capitals.py.
"""

from _ealib import GOLD, INK, rgb


def draw_famen_temple(c, x, base):
    """Famen Temple: the 148m namaste dagoba — two colossal golden palms
    joined in prayer rising either side of the small tang pagoda they
    shelter, the reliquary of the buddha's finger bone."""
    gold = rgb(212, 168, 84)
    dark = rgb(168, 128, 58)
    # two palms — tall curved forms leaning inward, meeting at the apex
    c.fill_poly([(x - 8, base), (x - 7, base - 12), (x - 4, base - 21), (x - 1, base - 26), (x, base - 22), (x - 2, base - 14), (x - 3, base)], gold)
    c.fill_poly([(x + 8, base), (x + 7, base - 12), (x + 4, base - 21), (x + 1, base - 26), (x, base - 22), (x + 2, base - 14), (x + 3, base)], gold)
    c.line(x - 1, base - 26, x, base - 22, dark)
    c.line(x + 1, base - 26, x, base - 22, dark)
    # fingertip seams on the palms
    for fy in range(base - 18, base - 8, 3):
        c.line(x - 6, fy, x - 3, fy + 1, dark)
        c.line(x + 6, fy, x + 3, fy + 1, dark)
    # the little tang pagoda sheltered in the cleft
    w = 4
    y = base
    for _ in range(3):
        c.fill_rect(x - w // 2, y - 2, x + w // 2, y, rgb(150, 60, 40))
        c.fill_rect(x - w // 2 - 1, y - 3, x + w // 2 + 1, y - 2, rgb(90, 88, 84))
        y -= 3
        w = max(2, w - 1)
    c.set(x, y - 1, GOLD)


def draw_baoji_bronze_ware_museum(c, x, base):
    """Baoji Bronze Ware Museum: the bronze vessel breaking out of the loess
    — rammed-earth terraces stepping up shigu hill, the oval bronze-clad
    hall bursting from the yellow mound, zhou-que gate towers at the entry."""
    earth = rgb(198, 162, 108)
    dark = rgb(156, 124, 78)
    bronze = rgb(88, 102, 70)
    bronze_hi = rgb(128, 142, 102)
    # stepped loess terraces
    c.fill_rect(x - 13, base - 2, x + 13, base, earth)
    c.fill_rect(x - 10, base - 4, x + 10, base - 2, earth)
    c.fill_rect(x - 7, base - 6, x + 7, base - 4, earth)
    c.line(x - 13, base - 2, x + 13, base - 2, dark)
    c.line(x - 10, base - 4, x + 10, base - 4, dark)
    c.line(x - 7, base - 6, x + 7, base - 6, dark)
    # the bronze hall erupting from the mound — a great ding vessel body
    # with its two upright ears, bronze sheen catching the light
    c.fill_ellipse(x, base - 9, 5, 4, bronze)
    c.fill_rect(x - 5, base - 9, x + 5, base - 6, bronze)
    c.fill_ellipse(x - 1, base - 10, 3, 2, bronze_hi)
    # upright ding ears
    c.fill_rect(x - 4, base - 14, x - 3, base - 12, bronze)
    c.fill_rect(x + 3, base - 14, x + 4, base - 12, bronze)
    # banded vessel ornament lines
    c.line(x - 4, base - 8, x + 4, base - 8, bronze_hi)
    c.line(x - 5, base - 7, x + 5, base - 7, bronze_hi)
    # twin que gate towers flanking the terraces
    for qx in (x - 15, x + 14):
        c.fill_rect(qx, base - 6, qx + 1, base, dark)
        c.fill_rect(qx - 1, base - 7, qx + 2, base - 6, earth)
        c.set(qx, base - 8, dark)


def draw_baoji_stadium(c, x, base):
    """Baoji Stadium: the municipal athletics ground — open concrete bowl
    under a cantilevered west grandstand roof, slim floodlight pylons at
    the corners."""
    concrete = rgb(174, 170, 156)
    dark = rgb(96, 100, 96)
    shell = rgb(214, 210, 198)
    green = rgb(74, 140, 80)
    rust = rgb(172, 90, 54)
    # open bowl with red running track ring
    c.fill_ellipse(x, base - 4, 13, 4, concrete)
    c.fill_ellipse(x, base - 4, 11, 3, rust)
    c.fill_ellipse(x, base - 4, 8, 2, green)
    c.fill_rect(x - 7, base - 4, x + 7, base - 3, green)
    # the single cantilevered roof over the west stand only
    c.fill_poly([(x - 13, base - 9), (x - 4, base - 11), (x - 4, base - 8), (x - 12, base - 6)], shell)
    c.line(x - 13, base - 9, x - 4, base - 11, dark)
    # corner floodlight pylons with lamp bars
    for fx in (x - 11, x + 11):
        c.line(fx, base - 5, fx, base - 13, dark)
        c.fill_rect(fx - 2, base - 15, fx + 2, base - 13, shell)
        for lx in range(fx - 2, fx + 3):
            c.set(lx, base - 14, GOLD)


def draw_baoji_confucius_temple(c, x, base):
    """Baoji Confucius Temple: the dacheng hall on its stone terrace — red
    columns and plaster behind a white marble balustrade, the lingxing
    gate standing before the steps."""
    red = rgb(160, 62, 46)
    tile = rgb(96, 94, 90)
    marble = rgb(226, 222, 210)
    # stone terrace with balustrade dots
    c.fill_rect(x - 10, base - 2, x + 10, base, marble)
    for bx in range(x - 10, x + 11, 2):
        c.set(bx, base - 3, marble)
    # hall body, red columns against shadowed plaster
    c.fill_rect(x - 8, base - 8, x + 8, base - 2, red)
    for cx in range(x - 7, x + 8, 3):
        c.fill_rect(cx, base - 7, cx + 1, base - 2, INK)
    # great single hip roof with straight solemn ridge — confucian restraint
    c.fill_poly([(x - 10, base - 8), (x, base - 12), (x + 10, base - 8)], tile)
    c.line(x - 3, base - 11, x + 3, base - 11, rgb(70, 68, 64))
    c.set(x - 10, base - 9, tile)
    c.set(x + 10, base - 9, tile)
    # lingxing gate in front — two pillars and a small tiled cap
    for gx in (x - 13, x + 13):
        c.fill_rect(gx, base - 6, gx + 1, base, red)
    c.fill_rect(x - 14, base - 7, x + 15, base - 6, red)
    c.fill_poly([(x - 15, base - 7), (x, base - 9), (x + 15, base - 7)], tile)


def draw_jintai_temple(c, x, base):
    """Jintai Temple: the loess-hill taoist cloister — rows of arched cave
    chambers terraced into the yellow slope, the red-and-green jade
    emperor pavilion crowning the topmost terrace."""
    earth = rgb(196, 158, 104)
    dark = rgb(152, 120, 74)
    red = rgb(160, 62, 46)
    green_tile = rgb(78, 130, 88)
    # the terraced slope in three steps, each with cave arch row
    for tier, (tx0, tx1, ty) in enumerate(((x - 13, x + 13, base), (x - 9, x + 10, base - 4), (x - 5, x + 7, base - 8))):
        c.fill_rect(tx0, ty - 3, tx1, ty, earth)
        c.line(tx0, ty - 3, tx1, ty - 3, dark)
        for ax in range(tx0 + 2, tx1 - 1, 4):
            c.fill_rect(ax, ty - 2, ax + 1, ty, dark)
            c.set(ax, ty - 3, dark)
    # jade emperor pavilion on the crest — red columns, green tiled roofs
    c.fill_rect(x - 3, base - 13, x + 3, base - 11, red)
    c.fill_poly([(x - 4, base - 13), (x, base - 16), (x + 4, base - 13)], green_tile)
    c.fill_rect(x - 2, base - 17, x + 2, base - 16, red)
    c.fill_poly([(x - 3, base - 17), (x, base - 20), (x + 3, base - 17)], green_tile)
    c.set(x, base - 21, GOLD)


BESPOKE = {
    "baoji": [
        ("famen-temple", draw_famen_temple, 20),
        ("baoji-bronze-ware-museum", draw_baoji_bronze_ware_museum, 56),
        ("baoji-stadium", draw_baoji_stadium, 94),
        ("baoji-confucius-temple", draw_baoji_confucius_temple, 130),
        ("jintai-temple", draw_jintai_temple, 162),
    ]
}
