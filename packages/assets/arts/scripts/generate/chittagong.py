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
    """MA Aziz Stadium: Chattogram's cricket ground — a concrete 'mock Old
    Trafford' with pavilion, double-decker stand and steep leafy hill behind."""
    concrete = rgb(188, 186, 178)
    dark = rgb(132, 132, 126)
    green = rgb(62, 132, 72)
    hill = rgb(58, 112, 62)
    width = 26
    x0 = x - width // 2
    # steep tree-covered hill rising behind the ground
    c.fill_poly([(x0 - 2, base), (x0 + 3, base - 8), (x0 + 10, base - 4), (x0 + width + 1, base)], hill)
    # open playing field strip
    c.fill_rect(x0 + 3, base - 2, x0 + width - 3, base, green)
    # pavilion at midwicket — gabled clock-like center
    c.fill_rect(x - 3, base - 7, x + 3, base - 2, concrete)
    c.fill_poly([(x - 4, base - 7), (x, base - 10), (x + 4, base - 7)], concrete)
    c.set(x, base - 8, INK)
    # double-decker opposite grandstand
    c.fill_rect(x0 + 2, base - 6, x - 5, base - 2, concrete)
    c.fill_rect(x + 5, base - 6, x0 + width - 2, base - 2, concrete)
    c.line(x0 + 2, base - 4, x - 5, base - 4, dark)
    c.line(x + 5, base - 4, x0 + width - 2, base - 4, dark)
    # rows of simple bench windows rather than a continuous modern roof
    for wx in range(x0 + 3, x0 + width - 2, 3):
        if abs(wx - x) > 4:
            c.set(wx, base - 5, INK)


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
