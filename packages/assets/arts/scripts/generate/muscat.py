"""Bespoke landmark portraits for Muscat — one file per city so parallel
authoring never contends over the monolith.
"""

from generate.landmark_kit import GOLD, INK, rgb


CITY_ID = "muscat"


def draw_sultan_qaboos_mosque(c, x, base):
    """Sultan Qaboos Grand Mosque: the sandstone masterpiece — the
    great ribbed central dome rising in persian tiers, the soaring
    four-corner minaret rank and the towering main minaret."""
    sand = rgb(228, 212, 178)
    dark = rgb(182, 168, 138)
    width = 20
    x0 = x - width // 2
    c.fill_rect(x0, base - 6, x0 + width, base, sand)
    c.line(x0, base - 6, x0 + width, base - 6, dark)
    c.fill_ellipse(x - 5, base - 6, 2, 2, rgb(206, 190, 158))
    c.fill_ellipse(x + 5, base - 6, 2, 2, rgb(206, 190, 158))
    # the great ribbed dome — persian-tiered
    c.fill_rect(x - 2, base - 9, x + 2, base - 6, sand)
    c.fill_ellipse(x, base - 9, 3, 3, rgb(196, 178, 144))
    for rx in range(x - 2, x + 3, 2):
        c.line(rx, base - 9, rx, base - 12, dark)
    c.line(x, base - 12, x, base - 14, GOLD)
    # towering main minaret + corner pair
    for tx, h in ((x0 - 1, 17), (x0 + width, 17)):
        c.fill_rect(tx, base - h, tx + 1, base, sand)
        c.fill_rect(tx - 1, base - h + 4, tx + 2, base - h + 5, dark)
        c.fill_poly([(tx - 1, base - h), (tx, base - h - 3), (tx + 2, base - h)], rgb(100, 104, 112))
        c.line(tx, base - h - 3, tx, base - h - 4, GOLD)
    for wx in range(x0 + 2, x0 + width - 1, 4):
        c.fill_rect(wx, base - 4, wx, base - 2, INK)


def draw_muttrah_fort(c, x, base):
    """Muttrah Fort: the corniche citadel — white-and-ochre ramparts
    stepped along the rocky ridge, round towers over the harbor."""
    ochre = rgb(224, 202, 162)
    dark = rgb(178, 158, 122)
    # the rocky ridge — stepped footing
    c.fill_poly([(x - 10, base), (x - 4, base - 4), (x + 3, base - 4), (x + 9, base)], rgb(160, 148, 128))
    # ramparts stepping along the ridge
    c.fill_rect(x - 8, base - 6, x - 2, base - 4, ochre)
    c.fill_rect(x - 1, base - 7, x + 5, base - 4, ochre)
    c.line(x - 8, base - 6, x - 2, base - 6, dark)
    c.line(x - 1, base - 7, x + 5, base - 7, dark)
    for cx in range(x - 8, x + 5, 2):
        c.set(cx, base - 8 if cx >= x - 1 else base - 7, ochre)
    # round towers — the fort's watch pair
    for tx in (x - 8, x + 5):
        c.fill_rect(tx, base - 10, tx + 2, base - 4, ochre)
        c.fill_ellipse(tx + 1, base - 10, 1, 1, ochre)
        c.line(tx, base - 10, tx, base - 4, dark)


def draw_al_jalali(c, x, base):
    """Al Jalali Fort: the portuguese sea-fort on its rock — massive
    drum towers and sheer walls rising from the harbor water,
    guarding the old palace bay."""
    stone = rgb(216, 198, 166)
    dark = rgb(172, 156, 126)
    sea = rgb(70, 110, 148)
    # sea strip at the base
    c.fill_rect(x - 9, base - 1, x + 9, base, sea)
    # the sheer rock
    c.fill_poly([(x - 7, base - 1), (x - 3, base - 5), (x + 2, base - 5), (x + 6, base - 1)], rgb(150, 138, 118))
    # the fort walls rising sheer from the rock
    c.fill_rect(x - 4, base - 9, x + 4, base - 5, stone)
    c.line(x - 4, base - 9, x + 4, base - 9, dark)
    # massive drum towers — twin cylindrical bastions
    for tx in (x - 5, x + 3):
        c.fill_rect(tx, base - 12, tx + 2, base - 5, stone)
        c.fill_ellipse(tx + 1, base - 12, 1, 1, stone)
        c.line(tx, base - 12, tx, base - 5, dark)
        for cx in range(tx, tx + 3, 2):
            c.set(cx, base - 13, stone)


def draw_opera_muscat(c, x, base):
    """Royal Opera House Muscat: the rose-hued masterpiece — white marble
    mass, twin ribbed towers crowned with gold finials, omani arches."""
    marble = rgb(244, 240, 230)
    dark = rgb(198, 194, 184)
    width = 18
    x0 = x - width // 2
    # the marble mass
    c.fill_rect(x0, base - 6, x0 + width, base, marble)
    c.line(x0, base - 6, x0 + width, base - 6, dark)
    # twin ribbed towers — the opera's signature pair
    for tx in (x0 + 2, x0 + width - 3):
        c.fill_rect(tx, base - 10, tx + 2, base - 6, marble)
        c.line(tx, base - 10, tx, base - 6, dark)
        for rx in range(tx, tx + 3):
            c.line(rx, base - 10, rx, base - 7, dark)
        c.fill_poly([(tx - 1, base - 10), (tx + 1, base - 12), (tx + 3, base - 10)], GOLD)
    # central gable — the rose-hinted pediment
    c.fill_poly([(x - 3, base - 6), (x, base - 8), (x + 3, base - 6)], rgb(228, 206, 200))
    # omani arches across the front
    for wx in range(x0 + 2, x0 + width - 1, 3):
        c.fill_rect(wx, base - 3, wx, base - 1, INK)


def draw_sultan_qaboos_stadium(c, x, base):
    """Sultan Qaboos Stadium: Muscat's national arena — white winged canopy,
    turquoise seating accents and ochre desert hills behind."""
    white = rgb(238, 236, 220)
    turquoise = rgb(52, 138, 150)
    green = rgb(58, 132, 72)
    ochre = rgb(178, 132, 82)
    c.fill_poly([(x - 16, base - 5), (x - 9, base - 12), (x - 2, base - 7), (x + 8, base - 13), (x + 16, base - 5)], ochre)
    c.fill_ellipse(x, base - 4, 14, 5, white)
    c.fill_ellipse(x, base - 4, 11, 4, turquoise)
    c.fill_ellipse(x, base - 4, 8, 3, green)
    c.fill_rect(x - 8, base - 4, x + 8, base - 2, green)
    # dramatic wing-shaped white roof canopy
    c.fill_poly([(x - 12, base - 9), (x - 2, base - 14), (x + 12, base - 9), (x + 9, base - 8), (x - 9, base - 8)], white)

LANDMARKS = [
    ("sultan-qaboos-grand-mosque", draw_sultan_qaboos_mosque, 20),
    ("muttrah-fort", draw_muttrah_fort, 56),
    ("al-jalali-fort", draw_al_jalali, 94),
    ("royal-opera-house-muscat", draw_opera_muscat, 130),
    ("sultan-qaboos-stadium", draw_sultan_qaboos_stadium, 162),
]
