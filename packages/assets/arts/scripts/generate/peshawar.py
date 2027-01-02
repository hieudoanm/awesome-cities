"""Bespoke landmark portraits for Peshawar — one file per city so parallel
authoring never contends over the monolith.
"""

from generate.landmark_kit import GOLD, INK, rgb


CITY_ID = "peshawar"


def draw_bala_hissar(c, x, base):
    """Bala Hissar Fort: the high fort of the frontier — massive mud-
    brick ramparts crowning the city mound, drum towers, rebuilt by
    the durranis over mughal and sikh bones."""
    mud = rgb(196, 160, 112)
    dark = rgb(158, 124, 84)
    c.fill_poly([(x - 10, base), (x - 5, base - 3), (x + 4, base - 3), (x + 9, base)], rgb(170, 152, 122))
    # massive ramparts
    c.fill_rect(x - 7, base - 7, x + 6, base - 3, mud)
    c.line(x - 7, base - 7, x + 6, base - 7, dark)
    for cx in range(x - 6, x + 6, 2):
        c.set(cx, base - 8, mud)
    # drum towers
    for tx in (x - 8, x + 5):
        c.fill_rect(tx, base - 10, tx + 2, base - 3, mud)
        c.fill_ellipse(tx + 1, base - 10, 1, 1, mud)
        c.line(tx, base - 10, tx, base - 3, dark)
        for cx in range(tx, tx + 3, 2):
            c.set(cx, base - 11, mud)


def draw_mahabat_khan(c, x, base):
    """Mahabat Khan Mosque: the mughal jewel of the old city — white
    marble-and-fresco prayer hall, three domes, twin towering minarets
    rising over the qissa khwani bazaar."""
    white = rgb(240, 238, 232)
    dark = rgb(194, 192, 186)
    width = 16
    x0 = x - width // 2
    c.fill_rect(x0, base - 6, x0 + width, base, white)
    c.line(x0, base - 6, x0 + width, base - 6, dark)
    # three domes — the mughal rhythm
    for dx in (x - 4, x, x + 4):
        c.fill_rect(dx - 1, base - 7, dx + 1, base - 6, white)
        c.fill_ellipse(dx, base - 7, 2, 2, rgb(216, 214, 208))
        c.line(dx, base - 9, dx, base - 10, GOLD)
    # arched entry trio
    for ax in range(x0 + 2, x0 + width - 1, 4):
        c.fill_rect(ax, base - 3, ax, base - 1, INK)
    # twin towering minarets
    for tx in (x0 - 1, x0 + width):
        c.fill_rect(tx, base - 14, tx + 1, base, white)
        c.fill_rect(tx - 1, base - 10, tx + 2, base - 9, dark)
        c.fill_rect(tx - 1, base - 6, tx + 2, base - 5, dark)
        c.fill_poly([(tx - 1, base - 14), (tx, base - 17), (tx + 2, base - 14)], rgb(100, 104, 112))
        c.line(tx, base - 17, tx, base - 19, GOLD)


def draw_peshawar_museum(c, x, base):
    """Peshawar Museum: the gandhara treasury — victorian red-brick hall with
    white stone dressings, arched windows, colonial cupola."""
    brick = rgb(172, 88, 62)
    dark = rgb(132, 64, 46)
    white = rgb(238, 236, 228)
    # victorian brick mass — white-dressed arched windows
    c.fill_rect(x - 6, base - 5, x + 6, base, brick)
    for px in range(x - 4, x + 5, 3):
        c.fill_rect(px, base - 4, px + 1, base - 1, INK)
        c.fill_ellipse(px, base - 4, 0, 0, INK)
        c.line(px - 1, base - 4, px + 2, base - 4, white)
    c.line(x - 6, base - 2, x + 6, base - 2, dark)
    # white parapet line — colonial dressing
    c.line(x - 6, base - 5, x + 6, base - 5, white)
    # central cupola — small white dome on the roofline
    c.fill_rect(x - 1, base - 7, x + 1, base - 5, white)
    c.fill_ellipse(x, base - 7, 2, 1, white)
    c.line(x, base - 9, x, base - 10, INK)


def draw_islamia_college(c, x, base):
    """Islamia College Peshawar: the mughal-revival campus — red-brick
    facade with white striping, central clock tower crowned by a dome,
    the frontier's oxford."""
    red = rgb(182, 96, 62)
    dark = rgb(144, 72, 44)
    cream = rgb(236, 228, 210)
    width = 18
    x0 = x - width // 2
    # long collegiate facade
    c.fill_rect(x0, base - 5, x0 + width, base, red)
    c.line(x0, base - 5, x0 + width, base - 5, dark)
    # white striping — the mughal-revival banding
    c.line(x0, base - 3, x0 + width, base - 3, cream)
    for wx in range(x0 + 1, x0 + width - 1, 3):
        c.fill_rect(wx, base - 3, wx, base - 1, INK)
    # central clock tower — domed crown rising over the facade
    c.fill_rect(x - 1, base - 9, x + 1, base - 5, red)
    c.line(x - 1, base - 9, x - 1, base - 5, dark)
    c.line(x + 1, base - 9, x + 1, base - 5, dark)
    c.fill_circle(x, base - 7, 1, INK)
    c.set(x, base - 7, cream)
    c.fill_ellipse(x, base - 9, 1, 1, cream)
    c.line(x, base - 10, x, base - 12, GOLD)


def draw_arbab_niaz(c, x, base):
    """Arbab Niaz Stadium: peshawar's cricket ground — low ring around the
    green, covered pavilion end, the khyber's dusty light towers."""
    green = rgb(84, 140, 88)
    concrete = rgb(200, 194, 184)
    dark = rgb(156, 150, 142)
    width = 24
    x0 = x - width // 2
    # green outfield
    c.fill_rect(x0 + 1, base - 1, x0 + width - 1, base, green)
    # low dusty-concrete ring
    c.fill_rect(x0 + 2, base - 4, x0 + width - 2, base - 1, concrete)
    c.line(x0 + 2, base - 4, x0 + width - 2, base - 4, dark)
    # covered pavilion — pitched slab at one end
    c.fill_poly([(x0 + 3, base - 4), (x0 + 4, base - 8), (x0 + 10, base - 8), (x0 + 9, base - 4)], concrete)
    c.line(x0 + 4, base - 8, x0 + 10, base - 8, dark)
    # dusty light towers — tall lattice pair at the open end
    for px in (x0 + width - 5, x0 + width - 2):
        c.line(px, base - 4, px, base - 12, dark)
        c.fill_rect(px - 1, base - 13, px + 1, base - 12, INK)


def draw_cunningham_clock(c, x, base):
    """Cunningham Clock Tower: ghanta ghar of peshawar — white victorian
    clock tower, four-faced dial stage, the cantonment's landmark."""
    white = rgb(240, 238, 230)
    dark = rgb(192, 188, 178)
    grey = rgb(120, 124, 130)
    # tower shaft — white victorian stages, slightly tapering
    c.fill_poly([(x - 2, base), (x - 1, base - 9), (x + 1, base - 9), (x + 2, base)], white)
    c.line(x - 2, base, x - 1, base - 9, dark)
    c.line(x + 1, base - 9, x + 2, base, dark)
    # string courses — victorian banding
    c.line(x - 1, base - 4, x + 1, base - 4, dark)
    c.line(x - 1, base - 6, x + 1, base - 6, dark)
    # the four-faced dial stage — wider clock box
    c.fill_rect(x - 2, base - 12, x + 2, base - 9, white)
    c.line(x - 2, base - 12, x + 2, base - 12, dark)
    c.fill_circle(x, base - 10, 1, grey)
    # crenellated cap + small spire
    c.fill_rect(x - 2, base - 13, x + 2, base - 12, dark)
    c.fill_poly([(x - 1, base - 13), (x, base - 15), (x + 1, base - 13)], grey)



LANDMARKS = [
    ("bala-hissar-fort", draw_bala_hissar, 15),
    ("mahabat-khan-mosque", draw_mahabat_khan, 45),
    ("peshawar-museum", draw_peshawar_museum, 75),
    ("islamia-college-peshawar", draw_islamia_college, 105),
    ("arbab-niaz-stadium", draw_arbab_niaz, 135),
    ("cunningham-clock-tower-peshawar", draw_cunningham_clock, 165),
]
