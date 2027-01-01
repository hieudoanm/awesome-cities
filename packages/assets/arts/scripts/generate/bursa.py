"""Bespoke landmark portraits for Bursa — one file per city so parallel
authoring never contends over the monolith.
"""

from generate.landmark_kit import GOLD, INK, rgb


CITY_ID = "bursa"


def draw_grand_mosque_bursa(c, x, base):
    """Grand Mosque of Bursa — Ulu Cami: the seljuk-ottoman hypostyle
    giant — twenty domes in a grid across the vast roof, two minarets,
    the spiritual heart of the first ottoman capital."""
    stone = rgb(214, 200, 172)
    dark = rgb(172, 158, 132)
    lead = rgb(110, 116, 124)
    width = 20
    x0 = x - width // 2
    # the vast hypostyle mass
    c.fill_rect(x0, base - 6, x0 + width, base, stone)
    c.line(x0, base - 6, x0 + width, base - 6, dark)
    for wx in range(x0 + 2, x0 + width - 1, 4):
        c.fill_rect(wx, base - 4, wx, base - 2, INK)
    # the twenty-domed roof — a grid of small lead domes
    for dx in range(x0 + 1, x0 + width - 1, 3):
        c.fill_ellipse(dx, base - 6, 1, 1, lead)
    # twin minarets
    for tx in (x0 - 2, x0 + width + 1):
        c.fill_rect(tx, base - 13, tx + 1, base, stone)
        c.fill_rect(tx - 1, base - 9, tx + 2, base - 8, dark)
        c.fill_poly([(tx - 1, base - 13), (tx, base - 16), (tx + 2, base - 13)], lead)


def draw_green_mosque(c, x, base):
    """Green Mosque — Yesil Cami: the tiled masterpiece — the marble
    facade, twin minarets, the dome behind, glowing with the green-blue
    tiles that gave it the name."""
    marble = rgb(238, 234, 224)
    dark = rgb(192, 188, 178)
    green = rgb(74, 140, 118)
    lead = rgb(110, 116, 124)
    c.fill_rect(x - 7, base - 6, x + 7, base, marble)
    c.line(x - 7, base - 6, x + 7, base - 6, dark)
    # green-tile accents — the famous interior echoing outside
    c.line(x - 7, base - 3, x + 7, base - 3, green)
    # the dome behind
    c.fill_rect(x - 2, base - 8, x + 2, base - 6, marble)
    c.fill_ellipse(x, base - 8, 3, 2, lead)
    c.line(x, base - 10, x, base - 12, GOLD)
    # arched portal frame
    c.fill_rect(x - 1, base - 5, x + 1, base, INK)
    c.set(x - 1, base - 6, INK)
    c.set(x + 1, base - 6, INK)
    for tx in (x - 9, x + 8):
        c.fill_rect(tx, base - 12, tx + 1, base, marble)
        c.fill_rect(tx - 1, base - 9, tx + 2, base - 8, dark)
        c.fill_poly([(tx - 1, base - 12), (tx, base - 15), (tx + 2, base - 12)], lead)


def draw_bursa_walls(c, x, base):
    """Bursa City Walls: the ancient citadel ramparts — stone curtain
    walls, square towers, climbing the hill of the first capital."""
    stone = rgb(192, 174, 142)
    dark = rgb(154, 138, 108)
    c.fill_poly([(x - 10, base), (x - 5, base - 3), (x + 4, base - 3), (x + 9, base)], rgb(150, 138, 120))
    c.fill_rect(x - 7, base - 6, x + 6, base - 3, stone)
    c.line(x - 7, base - 6, x + 6, base - 6, dark)
    for cx in range(x - 6, x + 6, 2):
        c.set(cx, base - 7, stone)
    for tx in (x - 8, x + 5):
        c.fill_rect(tx, base - 9, tx + 2, base - 3, stone)
        c.line(tx, base - 9, tx, base - 3, dark)
        for cx in range(tx, tx + 3, 2):
            c.set(cx, base - 10, stone)


def draw_bursa_stadium(c, x, base):
    """Bursa Ataturk Stadium: the croco arena bowl — continuous ring,
    sweeping white cantilevered roof."""
    white = rgb(228, 230, 232)
    dark = rgb(182, 186, 192)
    width = 26
    x0 = x - width // 2
    c.fill_rect(x0 + 2, base - 5, x0 + width - 2, base, rgb(96, 102, 112))
    c.fill_rect(x0 + 3, base - 4, x0 + width - 3, base, white)
    c.line(x0 + 3, base - 2, x0 + width - 3, base - 2, dark)
    c.fill_ellipse(x, base - 8, width // 2 - 1, 2, white)
    c.line(x0 + 2, base - 8, x0 + width - 2, base - 8, dark)


def draw_emir_sultan(c, x, base):
    """Emir Sultan Mosque: the timber-and-stone sufi shrine — layered
    roofs, single leaded dome, twin slim minarets."""
    stone = rgb(216, 204, 180)
    dark = rgb(174, 162, 140)
    lead = rgb(110, 116, 124)
    c.fill_rect(x - 7, base - 5, x + 7, base, stone)
    c.line(x - 7, base - 5, x + 7, base - 5, dark)
    # layered roofs — the shrine's cascading silhouette
    c.fill_poly([(x - 6, base - 5), (x - 3, base - 7), (x + 3, base - 7), (x + 6, base - 5)], stone)
    c.fill_ellipse(x, base - 7, 2, 2, lead)
    c.line(x, base - 9, x, base - 11, GOLD)
    for wx in range(x - 5, x + 6, 3):
        c.fill_rect(wx, base - 3, wx, base - 1, INK)
    for tx in (x - 9, x + 8):
        c.fill_rect(tx, base - 11, tx + 1, base, stone)
        c.fill_rect(tx - 1, base - 8, tx + 2, base - 7, dark)
        c.fill_poly([(tx - 1, base - 11), (tx, base - 14), (tx + 2, base - 11)], lead)


LANDMARKS = [
    ("grand-mosque-of-bursa", draw_grand_mosque_bursa, 20),
    ("green-mosque-bursa", draw_green_mosque, 56),
    ("bursa-city-walls", draw_bursa_walls, 94),
    ("bursa-ataturk-stadium", draw_bursa_stadium, 130),
    ("emir-sultan-mosque", draw_emir_sultan, 162),
]
