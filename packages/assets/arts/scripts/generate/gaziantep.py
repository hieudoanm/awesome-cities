"""Bespoke landmark portraits for Gaziantep — one file per city so parallel
authoring never contends over the monolith.
"""

from generate.landmark_kit import GOLD, INK, rgb


CITY_ID = "gaziantep"


def draw_gaziantep_castle(c, x, base):
    """Gaziantep Castle: the great circular citadel on its ancient
    mound — a ring of stone towers around the drum-shaped keep,
    besieged legend of the turkish war of independence."""
    stone = rgb(198, 178, 144)
    dark = rgb(158, 140, 108)
    # the mound — broad sloping hill
    c.fill_poly([(x - 11, base), (x - 6, base - 4), (x + 5, base - 4), (x + 10, base)], rgb(150, 138, 118))
    # the circular rampart ring
    c.fill_rect(x - 7, base - 8, x + 6, base - 4, stone)
    c.fill_ellipse(x - 1, base - 8, 7, 2, stone)
    c.line(x - 7, base - 8, x - 7, base - 4, dark)
    c.line(x + 6, base - 8, x + 6, base - 4, dark)
    # tower bulges around the ring
    for tx in (x - 9, x - 1, x + 6):
        c.fill_rect(tx, base - 10, tx + 1, base - 4, stone)
        c.line(tx, base - 10, tx, base - 4, dark)
        c.set(tx, base - 11, stone)
        c.set(tx + 1, base - 11, stone)
    # inner keep mass
    c.fill_rect(x - 2, base - 11, x + 1, base - 8, stone)
    c.line(x - 2, base - 11, x + 1, base - 11, dark)


def draw_copper_bazaar_gate(c, x, base):
    """Copper Bazaar Gate: the old bazaar quarter portal — arched stone
    gateway into the lanes where the coppersmiths' hammers ring."""
    stone = rgb(204, 186, 154)
    dark = rgb(164, 146, 116)
    copper = rgb(186, 110, 60)
    # the portal mass
    c.fill_rect(x - 5, base - 7, x + 5, base, stone)
    c.line(x - 5, base - 7, x + 5, base - 7, dark)
    # crenellated parapet
    for cx in range(x - 5, x + 6, 2):
        c.set(cx, base - 8, stone)
    # the great arch — deep opening
    c.fill_rect(x - 1, base - 4, x + 1, base, INK)
    c.set(x - 1, base - 5, INK)
    c.set(x + 1, base - 5, INK)
    c.set(x, base - 6, INK)
    # copper gleam — the ware hanging inside the lane
    c.set(x - 1, base - 2, copper)
    c.set(x + 1, base - 1, copper)


def draw_kurtulus_mosque(c, x, base):
    """Kurtulus Mosque — the Liberation Mosque: the city's grand mosque,
    broad prayer hall under layered roof tiers, twin slim minarets."""
    cream = rgb(232, 222, 200)
    dark = rgb(186, 176, 154)
    lead = rgb(110, 116, 124)
    c.fill_rect(x - 8, base - 5, x + 8, base, cream)
    c.line(x - 8, base - 5, x + 8, base - 5, dark)
    # layered roof tiers + leaded dome
    c.fill_poly([(x - 6, base - 5), (x - 3, base - 7), (x + 3, base - 7), (x + 6, base - 5)], cream)
    c.fill_ellipse(x, base - 7, 3, 2, lead)
    c.line(x, base - 9, x, base - 11, GOLD)
    for wx in range(x - 6, x + 7, 3):
        c.fill_rect(wx, base - 3, wx, base - 1, INK)
    for tx in (x - 10, x + 9):
        c.fill_rect(tx, base - 12, tx + 1, base, cream)
        c.fill_rect(tx - 1, base - 9, tx + 2, base - 8, dark)
        c.fill_poly([(tx - 1, base - 12), (tx, base - 15), (tx + 2, base - 12)], lead)


def draw_gaziantep_museum(c, x, base):
    """Gaziantep Museum — Zeugma mosaic museum: the modern vault of the
    roman mosaics — long low mass, deep entrance, flat canopy."""
    white = rgb(228, 226, 220)
    dark = rgb(182, 180, 174)
    width = 18
    x0 = x - width // 2
    c.fill_rect(x0, base - 6, x0 + width, base, white)
    c.line(x0, base - 6, x0 + width, base - 6, dark)
    c.fill_rect(x - 1, base - 3, x + 1, base, INK)
    c.fill_rect(x - 3, base - 4, x - 2, base - 2, rgb(100, 128, 148))
    c.fill_rect(x + 2, base - 4, x + 3, base - 2, rgb(100, 128, 148))
    c.fill_rect(x0 - 1, base - 7, x0 + width + 1, base - 6, white)
    c.line(x0 - 1, base - 7, x0 + width + 1, base - 7, dark)


def draw_kalyon_stadium(c, x, base):
    """Kalyon Stadium: Gaziantep's enclosed football ground — a rounded
    white outer shell wrapped by the red club-colour ribbon."""
    white = rgb(226, 226, 220)
    dark = rgb(166, 166, 160)
    red = rgb(178, 42, 48)
    width = 27
    x0 = x - width // 2
    # closed rectangular bowl with rounded shoulders
    c.fill_rect(x0 + 3, base - 8, x0 + width - 3, base, white)
    c.fill_poly([(x0 + 3, base - 8), (x0 + 7, base - 11), (x0 + width - 7, base - 11), (x0 + width - 3, base - 8)], white)
    c.line(x0 + 4, base - 8, x0 + width - 4, base - 8, dark)
    # red horizontal wrap and vertical panel rhythm
    c.line(x0 + 3, base - 5, x0 + width - 3, base - 5, red)
    c.line(x0 + 3, base - 4, x0 + width - 3, base - 4, red)
    for rx in range(x0 + 5, x0 + width - 3, 4):
        c.line(rx, base - 8, rx, base - 1, rgb(202, 202, 196))
    c.line(x0 + 7, base - 11, x0 + width - 7, base - 11, dark)


LANDMARKS = [
    ("gaziantep-castle", draw_gaziantep_castle, 20),
    ("copper-bazaar-gate", draw_copper_bazaar_gate, 56),
    ("kurtulus-mosque", draw_kurtulus_mosque, 94),
    ("gaziantep-museum", draw_gaziantep_museum, 130),
    ("kalyon-stadium", draw_kalyon_stadium, 162),
]
