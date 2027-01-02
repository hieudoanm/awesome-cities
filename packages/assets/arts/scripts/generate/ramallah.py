"""Bespoke landmark portraits for Ramallah — one file per city so parallel
authoring never contends over the monolith.
"""

from generate.landmark_kit import GOLD, INK, rgb


CITY_ID = "ramallah"


def draw_arafat_mausoleum(c, x, base):
    """Yasser Arafat Mausoleum: the tomb of the rais — the pale stone
    cube set in its glass pavilion, the guard of honor, the rail-car
    stone wall behind."""
    stone = rgb(232, 220, 198)
    dark = rgb(186, 174, 152)
    glass = rgb(150, 180, 200)
    # the glass pavilion — transparent cube around the tomb
    c.fill_rect(x - 4, base - 6, x + 4, base, glass)
    c.line(x - 4, base - 6, x + 4, base - 6, dark)
    for wx in range(x - 4, x + 5, 2):
        c.line(wx, base - 6, wx, base, dark)
    # the pale tomb stone inside
    c.fill_rect(x - 1, base - 3, x + 1, base, stone)
    c.line(x - 1, base - 3, x + 1, base - 3, dark)
    # flat canopy roof
    c.fill_rect(x - 5, base - 7, x + 5, base - 6, stone)
    c.line(x - 5, base - 7, x + 5, base - 7, dark)


def draw_cultural_palace(c, x, base):
    """Ramallah Cultural Palace: the modern auditorium — sweeping white
    curved roof over glass mass, the arts beacon of the hills."""
    white = rgb(238, 236, 230)
    dark = rgb(192, 190, 184)
    glass = rgb(110, 146, 170)
    width = 18
    x0 = x - width // 2
    # glass mass
    c.fill_rect(x0, base - 5, x0 + width, base, glass)
    c.line(x0, base - 5, x0 + width, base - 5, dark)
    for wx in range(x0 + 1, x0 + width, 3):
        c.line(wx, base - 4, wx, base, dark)
    # sweeping curved roof — the sail-like canopy
    c.fill_poly([(x0 - 1, base - 5), (x0 + 4, base - 8), (x0 + width - 4, base - 7), (x0 + width + 1, base - 5)], white)
    c.line(x0 - 1, base - 5, x0 + 4, base - 8, dark)
    c.line(x0 + 4, base - 8, x0 + width - 4, base - 7, dark)


def draw_al_amari_mosque(c, x, base):
    """Al-Amari Mosque: the stone mosque of the camp quarter — small
    dome, single minaret, limestone mass."""
    lime = rgb(228, 216, 192)
    dark = rgb(182, 170, 148)
    lead = rgb(110, 116, 124)
    c.fill_rect(x - 6, base - 5, x + 6, base, lime)
    c.line(x - 6, base - 5, x + 6, base - 5, dark)
    c.fill_rect(x - 2, base - 7, x + 2, base - 5, lime)
    c.fill_ellipse(x, base - 7, 2, 2, lead)
    c.line(x, base - 9, x, base - 11, GOLD)
    c.fill_rect(x - 1, base - 3, x + 1, base, INK)
    tx = x + 8
    c.fill_rect(tx, base - 12, tx + 1, base, lime)
    c.fill_rect(tx - 1, base - 9, tx + 2, base - 8, dark)
    c.fill_poly([(tx - 1, base - 12), (tx, base - 15), (tx + 2, base - 12)], lead)


def draw_mukataa(c, x, base):
    """Mukataa Government Compound: the presidential headquarters —
    broad stone administrative mass, columned entry, flag of the state."""
    stone = rgb(224, 214, 194)
    dark = rgb(180, 170, 150)
    width = 18
    x0 = x - width // 2
    c.fill_rect(x0, base - 6, x0 + width, base, stone)
    c.line(x0, base - 6, x0 + width, base - 6, dark)
    # columned entry
    for px in range(x - 2, x + 3, 2):
        c.line(px, base - 5, px, base, dark)
    c.fill_rect(x - 1, base - 3, x + 1, base, INK)
    for wx in range(x0 + 2, x0 + width - 1, 4):
        c.fill_rect(wx, base - 4, wx, base - 2, INK)
    # the flag
    c.line(x, base - 6, x, base - 10, rgb(110, 110, 110))
    c.fill_rect(x, base - 10, x + 3, base - 8, rgb(178, 60, 54))
    c.line(x, base - 9, x + 3, base - 9, rgb(240, 240, 240))
    c.line(x, base - 8, x + 3, base - 8, rgb(40, 40, 40))


def draw_dura_stadium(c, x, base):
    """Dura International Stadium: Palestine's still-growing football ground —
    broad completed west/south stands open at one end, green pitch below the hills."""
    concrete = rgb(190, 182, 164)
    dark = rgb(122, 116, 102)
    green = rgb(58, 126, 70)
    red = rgb(164, 52, 44)
    hill = rgb(136, 128, 104)
    c.fill_poly([(x - 15, base), (x - 8, base - 5), (x - 2, base), (x + 8, base - 6), (x + 15, base)], hill)
    c.fill_rect(x - 12, base - 5, x + 5, base, concrete)
    c.fill_rect(x - 10, base - 4, x + 3, base - 1, green)
    c.line(x - 12, base - 5, x + 5, base - 5, dark)
    c.fill_rect(x - 12, base - 7, x - 2, base - 6, red)
    c.fill_rect(x - 2, base - 7, x + 5, base - 6, rgb(34, 34, 34))
    c.fill_rect(x - 7, base - 9, x + 2, base - 8, concrete)
    c.fill_poly([(x - 8, base - 9), (x - 3, base - 11), (x + 3, base - 9)], rgb(220, 216, 202))
    c.line(x + 6, base - 1, x + 12, base - 1, dark)

LANDMARKS = [
    ("yasser-arafat-mausoleum", draw_arafat_mausoleum, 20),
    ("ramallah-cultural-palace", draw_cultural_palace, 56),
    ("al-amari-mosque", draw_al_amari_mosque, 94),
    ("mukataa-government-compound", draw_mukataa, 130),
    ("dura-international-stadium", draw_dura_stadium, 162),
]
