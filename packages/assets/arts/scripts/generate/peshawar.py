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
    """Peshawar Museum: the gandhara treasury — red-brick raj mass,
    arched verandas, small central dome over the fasting buddhas."""
    red = rgb(178, 94, 64)
    dark = rgb(140, 70, 46)
    cream = rgb(232, 222, 200)
    width = 16
    x0 = x - width // 2
    c.fill_rect(x0, base - 5, x0 + width, base, red)
    c.line(x0, base - 5, x0 + width, base - 5, dark)
    c.line(x0, base - 3, x0 + width, base - 3, cream)
    for wx in range(x0 + 2, x0 + width - 1, 4):
        c.fill_rect(wx, base - 3, wx, base - 1, INK)
    c.fill_ellipse(x, base - 5, 2, 1, cream)
    c.line(x, base - 6, x, base - 8, GOLD)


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
    """Arbab Niaz Stadium: the frontier cricket bowl — continuous ring,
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


def draw_cunningham_clock(c, x, base):
    """Cunningham Clock Tower: the victorian timekeeper of the saddar —
    stone shaft, four-dial crown, small pyramid cap."""
    stone = rgb(212, 196, 170)
    dark = rgb(170, 156, 132)
    c.fill_rect(x - 2, base - 4, x + 2, base, stone)
    c.fill_rect(x - 1, base - 10, x + 1, base - 4, stone)
    c.line(x - 2, base - 4, x - 2, base, dark)
    c.line(x - 1, base - 10, x - 1, base - 4, dark)
    c.line(x + 1, base - 10, x + 1, base - 4, dark)
    c.fill_circle(x, base - 9, 1, INK)
    c.set(x, base - 9, stone)
    c.fill_poly([(x - 2, base - 11), (x, base - 14), (x + 2, base - 11)], rgb(100, 104, 112))
    c.line(x, base - 14, x, base - 16, GOLD)


LANDMARKS = [
    ("bala-hissar-fort", draw_bala_hissar, 15),
    ("mahabat-khan-mosque", draw_mahabat_khan, 45),
    ("peshawar-museum", draw_peshawar_museum, 75),
    ("islamia-college-peshawar", draw_islamia_college, 105),
    ("arbab-niaz-stadium", draw_arbab_niaz, 135),
    ("cunningham-clock-tower-peshawar", draw_cunningham_clock, 165),
]
