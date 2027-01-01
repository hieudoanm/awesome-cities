"""Bespoke landmark portraits for Chittagong — one file per city so parallel
authoring never contends over the monolith. The corpus carries this
city twice (chittagong + chattogram); chattogram.py re-exports this art.
"""

from generate.landmark_kit import GOLD, INK, rgb


CITY_ID = "chittagong"


def draw_court_building(c, x, base):
    """Chittagong Court Building: the hilltop colonial court — the red-
    brick raj edifice on its green eminence, columned verandas, the
    city's most imposing crown."""
    red = rgb(178, 94, 64)
    dark = rgb(140, 70, 46)
    cream = rgb(232, 222, 200)
    width = 18
    x0 = x - width // 2
    # hill footing
    c.fill_poly([(x0 - 1, base), (x0 + 2, base - 2), (x0 + width - 2, base - 2), (x0 + width + 1, base)], rgb(104, 140, 92))
    # long raj mass
    c.fill_rect(x0, base - 6, x0 + width, base - 2, red)
    c.line(x0, base - 6, x0 + width, base - 6, dark)
    # cream banding + columned veranda
    c.line(x0, base - 4, x0 + width, base - 4, cream)
    for px in range(x0 + 2, x0 + width - 1, 4):
        c.line(px, base - 4, px, base - 2, cream)
    # central pediment
    c.fill_poly([(x - 2, base - 6), (x, base - 9), (x + 2, base - 6)], red)
    c.line(x - 2, base - 6, x, base - 9, dark)
    c.line(x, base - 9, x + 2, base - 6, dark)


def draw_guliakhali_mosque(c, x, base):
    """Guliakhali Mosque: the ancient sultanate mosque — low broad
    prayer hall, rows of small terracotta domelets, thick corner
    turrets of the bengal style."""
    brick = rgb(188, 118, 72)
    dark = rgb(150, 88, 52)
    width = 16
    x0 = x - width // 2
    # broad low mass — the bengal sultanate profile
    c.fill_rect(x0, base - 5, x0 + width, base, brick)
    c.line(x0, base - 5, x0 + width, base - 5, dark)
    # rows of small domelets
    for dx in range(x0 + 1, x0 + width - 1, 3):
        c.fill_ellipse(dx, base - 5, 1, 1, rgb(160, 96, 56))
    # thick corner turrets — the bengal curved-cornice style
    for tx in (x0 - 1, x0 + width - 1):
        c.fill_rect(tx, base - 7, tx + 1, base, brick)
        c.line(tx, base - 7, tx, base, dark)
    # arched openings
    for wx in range(x0 + 2, x0 + width - 1, 4):
        c.fill_rect(wx, base - 3, wx, base - 1, INK)


def draw_ethnological_museum(c, x, base):
    """Ethnological Museum Chittagong: the tribal heritage house —
    modernist mass, deep veranda, the chittagong hill tracts' treasury."""
    cream = rgb(232, 224, 204)
    dark = rgb(186, 178, 158)
    width = 16
    x0 = x - width // 2
    c.fill_rect(x0, base - 5, x0 + width, base, cream)
    c.line(x0, base - 5, x0 + width, base - 5, dark)
    for px in range(x0 + 1, x0 + width, 3):
        c.line(px, base - 4, px, base, dark)
    for wx in range(x0 + 2, x0 + width - 1, 4):
        c.fill_rect(wx, base - 3, wx + 1, base - 2, rgb(100, 128, 148))
    c.fill_rect(x0 - 1, base - 6, x0 + width + 1, base - 5, cream)
    c.line(x0 - 1, base - 6, x0 + width + 1, base - 6, dark)


def draw_ma_aziz_stadium(c, x, base):
    """MA Aziz Stadium: the port city bowl — continuous ring, sweeping
    cantilevered roof."""
    white = rgb(228, 230, 232)
    dark = rgb(182, 186, 192)
    width = 26
    x0 = x - width // 2
    c.fill_rect(x0 + 2, base - 5, x0 + width - 2, base, rgb(96, 102, 112))
    c.fill_rect(x0 + 3, base - 4, x0 + width - 3, base, white)
    c.line(x0 + 3, base - 2, x0 + width - 3, base - 2, dark)
    c.fill_ellipse(x, base - 8, width // 2 - 1, 2, white)
    c.line(x0 + 2, base - 8, x0 + width - 2, base - 8, dark)


def draw_bayazid_shrine(c, x, base):
    """Bayazid Bostami Shrine: the sufi tomb of the turtle tank — white
    domed shrine, small minarets, the sacred pond where the tortoises
    of legend swim."""
    white = rgb(240, 238, 232)
    dark = rgb(194, 192, 186)
    teal = rgb(84, 140, 132)
    c.fill_rect(x - 5, base - 5, x + 5, base, white)
    c.line(x - 5, base - 5, x + 5, base - 5, dark)
    # central dome + domelets
    c.fill_rect(x - 1, base - 7, x + 1, base - 5, white)
    c.fill_ellipse(x, base - 7, 2, 2, rgb(216, 214, 208))
    c.line(x, base - 9, x, base - 11, GOLD)
    c.fill_ellipse(x - 3, base - 5, 1, 1, rgb(216, 214, 208))
    c.fill_ellipse(x + 3, base - 5, 1, 1, rgb(216, 214, 208))
    # arched entry
    c.fill_rect(x - 1, base - 3, x + 1, base, INK)
    # the turtle tank — water hint at the shrine's foot
    c.line(x - 5, base, x - 3, base, teal)
    c.line(x + 3, base, x + 5, base, teal)


LANDMARKS = [
    ("chittagong-court-building", draw_court_building, 20),
    ("guliakhali-mosque", draw_guliakhali_mosque, 56),
    ("ethnological-museum-chittagong", draw_ethnological_museum, 94),
    ("ma-aziz-stadium", draw_ma_aziz_stadium, 130),
    ("bayazid-bostami-shrine", draw_bayazid_shrine, 162),
]
