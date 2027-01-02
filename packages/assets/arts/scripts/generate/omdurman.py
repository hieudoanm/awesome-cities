"""Bespoke landmark portraits for Omdurman — one file per city so parallel
authoring never contends over the monolith.
"""

from generate.landmark_kit import GOLD, INK, paint_dome, rgb


CITY_ID = "omdurman"


def draw_mahdi_tomb(c, x, base):
    """Mahdi's Tomb: the great silver dome of the Mahdi — ribbed conical
    cupola crowning the square shrine, corner finials."""
    white = rgb(236, 234, 228)
    dark = rgb(190, 188, 182)
    silver = rgb(196, 200, 206)
    # square shrine body
    c.fill_rect(x - 6, base - 7, x + 6, base, white)
    c.fill_rect(x - 1, base - 4, x + 1, base, rgb(80, 68, 54))
    # corner finials
    for fx in (x - 6, x + 5):
        c.line(fx, base - 7, fx, base - 9, GOLD)
    # the great ribbed dome — tall conical profile
    for row in range(6):
        half = 5 - row
        c.fill_rect(x - half, base - 8 - row, x + half, base - 8 - row, silver)
        # ribs
        c.line(x - half, base - 8 - row, x + half, base - 8 - row, dark if row % 2 else silver)
    c.line(x, base - 14, x, base - 17, GOLD)
    c.set(x, base - 15, GOLD)


def draw_grand_market_gate(c, x, base):
    """Omdurman Grand Market gate: the arched entry into the souk —
    ochre brickwork, crenellated top, crowds of stalls beyond."""
    ochre = rgb(204, 162, 104)
    dark = rgb(162, 126, 78)
    width = 18
    x0 = x - width // 2
    # gatehouse mass
    c.fill_rect(x0, base - 8, x0 + width, base, ochre)
    # brick coursing
    for by in range(base - 2, base - 8, -2):
        c.line(x0, by, x0 + width, by, dark)
    # crenellations
    for cx in range(x0, x0 + width + 1, 2):
        c.set(cx, base - 9, ochre)
    # the great arch
    c.fill_rect(x - 2, base - 5, x + 2, base, rgb(64, 48, 34))
    c.fill_circle(x, base - 5, 2, rgb(64, 48, 34))


def draw_al_nilin(c, x, base):
    """Al-Nilin Mosque — the Omdurman riverfront mosque: twin soaring
    pencil minarets over the low modernist prayer hall."""
    white = rgb(238, 236, 230)
    dark = rgb(192, 190, 184)
    # low modernist hall
    c.fill_rect(x - 9, base - 5, x + 9, base, white)
    c.fill_rect(x - 10, base - 6, x + 10, base - 5, white)
    c.line(x - 10, base - 6, x + 10, base - 6, dark)
    for ax in range(x - 7, x + 8, 3):
        c.fill_rect(ax, base - 3, ax + 1, base, rgb(80, 68, 54))
    # twin soaring minarets
    for tx in (x - 7, x + 6):
        c.fill_rect(tx, base - 18, tx + 1, base - 6, white)
        c.fill_rect(tx - 1, base - 13, tx + 2, base - 12, dark)
        c.fill_poly([(tx - 1, base - 18), (tx, base - 21), (tx + 2, base - 18)], rgb(100, 104, 112))
        c.line(tx, base - 21, tx, base - 23, GOLD)


def draw_omdurman_stadium(c, x, base):
    """Omdurman Stadium: Sudanese football bowl — sun-baked concrete terraces,
    red seating band and broad open oval under the desert sky."""
    sand = rgb(196, 164, 112)
    red = rgb(178, 62, 44)
    green = rgb(58, 132, 72)
    white = rgb(232, 230, 214)
    c.fill_ellipse(x, base - 5, 14, 6, sand)
    c.fill_ellipse(x, base - 5, 11, 4, red)
    c.fill_ellipse(x, base - 5, 8, 3, green)
    c.fill_rect(x - 8, base - 5, x + 8, base - 3, green)
    # slim VIP canopy at one side
    c.fill_rect(x - 9, base - 11, x + 2, base - 9, white)
    c.line(x - 9, base - 11, x + 2, base - 11, INK)
    for px in range(x - 8, x + 2, 5):
        c.line(px, base - 9, px, base - 6, sand)

def draw_khalifa_house(c, x, base):
    """Khalifa House Museum: the Mahdist courtyard house — mud-brick
    walls, small high windows, flat timber-beamed roofline."""
    mud = rgb(190, 148, 98)
    dark = rgb(150, 112, 72)
    width = 20
    x0 = x - width // 2
    # mud-brick mass — slightly irregular top
    c.fill_rect(x0, base - 7, x0 + width, base, mud)
    c.line(x0 + 4, base - 8, x0 + 9, base - 8, mud)
    c.line(x0 + 14, base - 8, x0 + 17, base - 8, mud)
    # brick coursing texture
    for by in range(base - 1, base - 7, -2):
        c.line(x0, by, x0 + width, by, dark)
    # small high windows
    for wx in range(x0 + 2, x0 + width - 1, 4):
        c.set(wx, base - 5, INK)
    # protruding timber beam ends
    for bx in range(x0 + 1, x0 + width, 3):
        c.set(bx, base - 7, dark)
    # doorway
    c.fill_rect(x - 1, base - 3, x + 1, base, rgb(64, 48, 34))


LANDMARKS = [
    ("mahdi-tomb-omdurman", draw_mahdi_tomb, 20),
    ("omdurman-grand-market-gate", draw_grand_market_gate, 56),
    ("al-nilin-mosque", draw_al_nilin, 94),
    ("omdurman-stadium", draw_omdurman_stadium, 130),
    ("khalifa-house-museum", draw_khalifa_house, 162),
]
